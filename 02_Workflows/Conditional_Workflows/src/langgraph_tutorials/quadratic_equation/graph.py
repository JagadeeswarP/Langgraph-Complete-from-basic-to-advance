"""Build and expose the compiled quadratic-equation graph."""

from langgraph.graph import END, START, StateGraph

from .nodes import (
    calculate_complex_roots,
    calculate_discriminant,
    calculate_repeated_root,
    calculate_two_real_roots,
    route_by_discriminant,
)
from .state import QuadraticState


def build_graph():
    """Construct and compile the conditional workflow."""
    graph = StateGraph(QuadraticState)
    graph.add_node("calculate_discriminant", calculate_discriminant)
    graph.add_node("two_real_roots", calculate_two_real_roots)
    graph.add_node("repeated_root", calculate_repeated_root)
    graph.add_node("complex_roots", calculate_complex_roots)

    graph.add_edge(START, "calculate_discriminant")
    graph.add_conditional_edges(
        "calculate_discriminant",
        route_by_discriminant,
        {
            "two_real_roots": "two_real_roots",
            "repeated_root": "repeated_root",
            "complex_roots": "complex_roots",
        },
    )
    graph.add_edge("two_real_roots", END)
    graph.add_edge("repeated_root", END)
    graph.add_edge("complex_roots", END)
    return graph.compile()


quadratic_graph = build_graph()


def solve_quadratic(a: float, b: float, c: float) -> QuadraticState:
    """Validate coefficients, execute the graph, and return its final state."""
    if a == 0:
        raise ValueError("Coefficient 'a' must not be zero for a quadratic equation.")
    return quadratic_graph.invoke({"a": a, "b": b, "c": c})
