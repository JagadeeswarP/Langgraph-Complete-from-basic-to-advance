"""Node and routing functions for the quadratic-equation workflow."""

from math import sqrt

from .state import QuadraticState


def calculate_discriminant(state: QuadraticState) -> dict:
    """Calculate D = b² - 4ac and return the state update."""
    a, b, c = state["a"], state["b"], state["c"]
    return {"discriminant": b**2 - 4 * a * c}


def route_by_discriminant(state: QuadraticState) -> str:
    """Select the branch associated with the discriminant's sign."""
    discriminant = state["discriminant"]
    if discriminant > 0:
        return "two_real_roots"
    if discriminant == 0:
        return "repeated_root"
    return "complex_roots"


def calculate_two_real_roots(state: QuadraticState) -> dict:
    """Calculate two distinct real roots when D is positive."""
    a, b, d = state["a"], state["b"], state["discriminant"]
    return {
        "roots": [complex((-b + sqrt(d)) / (2 * a), 0), complex((-b - sqrt(d)) / (2 * a), 0)],
        "result": "The equation has two distinct real roots.",
    }


def calculate_repeated_root(state: QuadraticState) -> dict:
    """Calculate the repeated real root when D is zero."""
    root = -state["b"] / (2 * state["a"])
    return {
        "roots": [complex(root, 0), complex(root, 0)],
        "result": "The equation has one repeated real root.",
    }


def calculate_complex_roots(state: QuadraticState) -> dict:
    """Calculate two complex conjugate roots when D is negative."""
    a, b, d = state["a"], state["b"], state["discriminant"]
    real_part = -b / (2 * a)
    imaginary_part = sqrt(-d) / (2 * abs(a))
    return {
        "roots": [complex(real_part, imaginary_part), complex(real_part, -imaginary_part)],
        "result": "The equation has two complex conjugate roots.",
    }
