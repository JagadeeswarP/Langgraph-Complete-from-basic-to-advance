"""Build and expose the LLM-powered conditional question router."""

from langgraph.graph import END, START, StateGraph

from .nodes import (
    answer_career,
    answer_general,
    answer_technical,
    choose_route,
    classify_question,
)
from .state import ChatState


def build_graph():
    """Construct and compile the question-classification workflow."""
    graph = StateGraph(ChatState)
    graph.add_node("classify", classify_question)
    graph.add_node("technical", answer_technical)
    graph.add_node("career", answer_career)
    graph.add_node("general", answer_general)
    graph.add_edge(START, "classify")
    graph.add_conditional_edges(
        "classify",
        choose_route,
        {
            "technical": "technical",
            "career": "career",
            "general": "general",
        },
    )
    graph.add_edge("technical", END)
    graph.add_edge("career", END)
    graph.add_edge("general", END)
    return graph.compile()
