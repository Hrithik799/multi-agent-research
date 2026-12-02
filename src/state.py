from typing import Annotated, Literal, TypedDict
from langgraph.graph.message import add_messages

class ResearchState(TypedDict):
    messages: Annotated[list, add_messages]
    question: str
    findings: list[str]        # researcher output
    analysis: str              # analyst output
    draft: str                 # writer output
    critique: str              # critic feedback
    revision_count: int        # caps the reflection loop
    next: Literal["researcher", "analyst", "writer", "critic", "FINISH"]