from langgraph.graph import StateGraph, START, END

from state import ResearchState
from nodes import (
    coordinator_node,
    research_node,
    critic_node,
    summarizer_node,
    route_from_coordinator,
)


def create_research_graph():
    workflow = StateGraph(ResearchState)

    workflow.add_node("coordinator", coordinator_node)
    workflow.add_node("research", research_node)
    workflow.add_node("critic", critic_node)
    workflow.add_node("summarizer", summarizer_node)

    workflow.add_edge(START, "coordinator")

    workflow.add_conditional_edges(
        "coordinator",
        route_from_coordinator,
        {
            "research": "research",
            "critic": "critic",
            "summarize": "summarizer",
        },
    )

    workflow.add_edge("research", "coordinator")
    workflow.add_edge("critic", "coordinator")
    workflow.add_edge("summarizer", END)

    app = workflow.compile()
    return app