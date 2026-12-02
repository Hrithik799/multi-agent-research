from typing import Literal

from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel

from .config import MAX_REVISIONS, get_llm
from .state import ResearchState


class Route(BaseModel):
    next: Literal["researcher", "analyst", "writer", "critic", "FINISH"]
    reason: str


def supervisor_node(state: ResearchState) -> dict:
    # Hard stops: approved, or revision budget spent
    if state.get("critique") == "APPROVED" or state.get("revision_count", 0) >= MAX_REVISIONS:
        return {"next": "FINISH"}

    status = (
        f"findings: {'yes' if state.get('findings') else 'no'}\n"
        f"analysis: {'yes' if state.get('analysis') else 'no'}\n"
        f"draft: {'yes' if state.get('draft') else 'no'}\n"
        f"critique: {state.get('critique') or 'none yet'}"
    )
    route = get_llm().with_structured_output(Route).invoke([
        SystemMessage(content=(
            "You are a supervisor routing work between agents.\n"
            "Order: researcher -> analyst -> writer -> critic.\n"
            "If a draft exists and critique is 'none yet', go to critic.\n"
            "If critique contains feedback, go to writer.\n"
            "Pick exactly one next agent."
        )),
        HumanMessage(content=f"Question: {state['question']}\n\nProgress:\n{status}"),
    ])
    nxt = route.next
    if nxt != "researcher" and not state.get("findings"):
        nxt = "researcher"  # guardrail: never skip research
    return {"next": nxt}


def route_from_supervisor(state: ResearchState) -> str:
    return state["next"]