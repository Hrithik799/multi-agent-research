from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from pydantic import BaseModel

from .config import get_llm, text_of
from .state import ResearchState
from .tools import python_calc, web_search


def run_with_tools(system: str, user: str, tools: list, max_steps: int = 3) -> str:
    """Minimal tool-calling loop, capped to protect free-tier quota."""
    llm = get_llm().bind_tools(tools)
    tool_map = {t.name: t for t in tools}
    msgs = [SystemMessage(content=system), HumanMessage(content=user)]
    for _ in range(max_steps):
        ai = llm.invoke(msgs)
        msgs.append(ai)
        if not ai.tool_calls:
            return text_of(ai)
        for call in ai.tool_calls:
            out = tool_map[call["name"]].invoke(call["args"])
            msgs.append(ToolMessage(content=str(out), tool_call_id=call["id"]))
    final = get_llm().invoke(msgs + [HumanMessage(content="Summarize your findings now.")])
    return text_of(final)


def researcher(state: ResearchState) -> dict:
    out = run_with_tools(
        "You are a researcher. Use web_search (max 2 searches). Return bullet findings, and END EVERY "
        "bullet with its source URL in the form (https://...). Never state a figure without a URL.",
        state["question"],
        [web_search],
    )
    return {"findings": state.get("findings", []) + [out]}


def analyst(state: ResearchState) -> dict:
    out = run_with_tools(
        "You are an analyst. Extract key insights from the findings. Use python_calc for any "
        "numeric comparison. Return a short analysis.",
        f"Question: {state['question']}\n\nFindings:\n" + "\n".join(state["findings"]),
        [python_calc],
    )
    return {"analysis": out}


def writer(state: ResearchState) -> dict:
    critique = state.get("critique", "")
    feedback = f"\n\nRevise to address this critique:\n{critique}" if critique and critique != "APPROVED" else ""
    resp = get_llm().invoke([
        SystemMessage(content="You are a technical writer. Write a clear, structured brief (max 300 words). Cite sources ONLY as "
                              "full URLs taken from the findings, in a final 'Sources' list. Drop any claim that has no URL."),
        HumanMessage(content=f"Question: {state['question']}\n\nFindings:\n" + "\n".join(state["findings"])
                             + f"\n\nAnalysis:\n{state.get('analysis', '')}{feedback}"),
    ])
    return {"draft": text_of(resp), "critique": ""}  # clearing critique sends the draft back to the critic


class Critique(BaseModel):
    approved: bool
    feedback: str


def critic(state: ResearchState) -> dict:
    res = get_llm().with_structured_output(Critique).invoke([
        SystemMessage(content="You are a strict reviewer. REJECT if any source is not a real URL from the findings, if a statistic "
                              "has no URL, or if the draft doesn't answer the question. Otherwise approve. Give specific feedback."),
        HumanMessage(content=f"Question: {state['question']}\n\nDraft:\n{state['draft']}"),
    ])
    return {
        "critique": "APPROVED" if res.approved else res.feedback,
        "revision_count": state.get("revision_count", 0) + 1,
    }