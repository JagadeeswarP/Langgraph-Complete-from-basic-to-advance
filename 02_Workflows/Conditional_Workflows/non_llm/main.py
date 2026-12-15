"""Conditional workflow: solve a quadratic equation without an LLM."""

from math import sqrt
from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class QuadraticState(TypedDict, total=False):
    """The shared data passed between graph nodes."""

    a: float
    b: float
    c: float
    discriminant: float
    roots: list[complex]
    result: str


def calculate_discriminant(state: QuadraticState) -> dict:
    """Calculate D = b² - 4ac and add it to the state."""
    a, b, c = state["a"], state["b"], state["c"]
    return {"discriminant": b**2 - 4 * a * c}


def route_by_discriminant(state: QuadraticState) -> str:
    """Return the route key that matches the discriminant."""
    discriminant = state["discriminant"]

    if discriminant > 0:
        return "two_real_roots"
    if discriminant == 0:
        return "repeated_root"
    return "complex_roots"


def calculate_two_real_roots(state: QuadraticState) -> dict:
    """Calculate two distinct real roots when D is positive."""
    a, b = state["a"], state["b"]
    d = state["discriminant"]

    root_1 = (-b + sqrt(d)) / (2 * a)
    root_2 = (-b - sqrt(d)) / (2 * a)

    return {
        "roots": [complex(root_1, 0), complex(root_2, 0)],
        "result": "The equation has two distinct real roots.",
    }


def calculate_repeated_root(state: QuadraticState) -> dict:
    """Calculate the repeated real root when D is zero."""
    a, b = state["a"], state["b"]
    root = -b / (2 * a)

    return {
        "roots": [complex(root, 0), complex(root, 0)],
        "result": "The equation has one repeated real root.",
    }


def calculate_complex_roots(state: QuadraticState) -> dict:
    """Calculate a pair of complex conjugate roots when D is negative."""
    a, b = state["a"], state["b"]
    d = state["discriminant"]

    real_part = -b / (2 * a)
    imaginary_part = sqrt(-d) / (2 * abs(a))

    return {
        "roots": [
            complex(real_part, imaginary_part),
            complex(real_part, -imaginary_part),
        ],
        "result": "The equation has two complex conjugate roots.",
    }


def build_graph():
    """Create, connect, and compile the conditional LangGraph."""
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
    """Validate input and execute the graph."""
    if a == 0:
        raise ValueError("Coefficient 'a' must not be zero.")

    return quadratic_graph.invoke({"a": a, "b": b, "c": c})


def main() -> None:
    """Read coefficients, run the graph, and print the final state."""
    print("Quadratic Equation Solver: ax² + bx + c = 0")

    try:
        a = float(input("Enter a: "))
        b = float(input("Enter b: "))
        c = float(input("Enter c: "))

        final_state = solve_quadratic(a, b, c)

        print(f"\nDiscriminant: {final_state['discriminant']}")
        print(final_state["result"])

        for index, root in enumerate(final_state["roots"], start=1):
            value = f"{root.real:g}" if root.imag == 0 else str(root)
            print(f"Root {index}: {value}")

    except ValueError as error:
        print(f"Input error: {error}")


if __name__ == "__main__":
    main()
