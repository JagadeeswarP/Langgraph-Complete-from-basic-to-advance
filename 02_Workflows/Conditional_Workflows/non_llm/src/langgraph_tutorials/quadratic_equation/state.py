"""State schema for the quadratic-equation workflow."""

from typing import TypedDict


class QuadraticState(TypedDict, total=False):
    """Values shared by nodes during one graph execution."""

    a: float
    b: float
    c: float
    discriminant: float
    roots: list[complex]
    result: str
