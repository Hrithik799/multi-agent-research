from langgraph.graph import END, START, StateGraph

from .agents import analyst, critic, researcher, writer
from .state import ResearchState
from .supervisor import route_from_supervisor, supervisor_node


def build_graph():
    g = StateGraph(ResearchState)

    g.add_node("supervisor", supervisor_node)
    g.add_node("researcher", researcher)
    g.add_node("analyst", analyst)
    g.add_node("writer", writer)
    g.add_node("critic", critic)

    g.add_edge(START, "supervisor")
    g.add_conditional_edges(
        "supervisor",
        route_from_supervisor,
        {
            "researcher": "researcher",
            "analyst": "analyst",
            "writer": "writer",
            "critic": "critic",
            "FINISH": END,
        },
    )
    # every worker reports back to the supervisor
    for node in ("researcher", "analyst", "writer", "critic"):
        g.add_edge(node, "supervisor")

    return g.compile()