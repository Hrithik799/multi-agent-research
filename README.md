# Multi-Agent Research Assistant (LangGraph Supervisor)

A supervisor-routed multi-agent system: **Researcher → Analyst → Writer → Critic**, with a bounded reflection loop. The critic rejects drafts with unsourced claims and sends them back to the writer.

## Architecture

```mermaid
flowchart TD
    S([START]) --> SUP{Supervisor}
    SUP -->|research| R[Researcher<br/>Tavily search]
    SUP -->|analyze| A[Analyst<br/>python_calc]
    SUP -->|write| W[Writer]
    SUP -->|review| C[Critic<br/>structured output]
    R --> SUP
    A --> SUP
    W --> SUP
    C --> SUP
    SUP -->|approved or max revisions| E([END])
```

## Key design decisions
- **Supervisor with guardrails:** LLM-based routing via structured output (`Route` schema), plus hard stops (approval, `MAX_REVISIONS=2`) and a rule that research can never be skipped.
- **Reflection loop:** the critic returns `approved` + `feedback` (Pydantic structured output) and rejects any claim without a source URL.
- **Cost control:** tool-calling loop capped at 3 steps, recursion limit of 25, and Gemini free-tier friendly.
- **Observability:** every run is traced in LangSmith (see below).
- **Provider-swappable:** the model is set via the `LLM_MODEL` env var.

## Trace
![LangSmith trace showing the writer-critic revision loop](traces/revision-loop.png)

## Run
```bash
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env   # add GOOGLE_API_KEY, TAVILY_API_KEY, LANGSMITH_API_KEY
python main.py "RAG vs fine-tuning: which is cheaper for a customer support bot?"
```

## Stack
LangGraph · LangChain · Gemini 2.5 Flash · Tavily · LangSmith · Pydantic

## Limitations
`python_calc` uses a restricted `eval`; a production version would use a sandboxed executor.