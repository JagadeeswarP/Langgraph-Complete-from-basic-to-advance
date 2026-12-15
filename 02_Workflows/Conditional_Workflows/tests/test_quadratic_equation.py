"""Tests for each branch of the quadratic-equation workflow."""

import pytest

from langgraph_tutorials.quadratic_equation.graph import solve_quadratic


def test_two_distinct_real_roots() -> None:
    result = solve_quadratic(1, -5, 6)
    assert result["discriminant"] == 1
    assert [root.real for root in result["roots"]] == [3, 2]
    assert all(root.imag == 0 for root in result["roots"])


def test_repeated_real_root() -> None:
    result = solve_quadratic(1, 2, 1)
    assert result["discriminant"] == 0
    assert [root.real for root in result["roots"]] == [-1, -1]


def test_complex_conjugate_roots() -> None:
    result = solve_quadratic(1, 2, 5)
    assert result["discriminant"] == -16
    assert result["roots"] == [complex(-1, 2), complex(-1, -2)]


def test_rejects_non_quadratic_equation() -> None:
    with pytest.raises(ValueError, match="must not be zero"):
        solve_quadratic(0, 2, 1)
