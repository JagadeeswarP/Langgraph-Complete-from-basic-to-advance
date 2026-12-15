"""Command-line entry point for the quadratic-equation example."""

from .graph import solve_quadratic


def main() -> None:
    """Collect coefficients, run the graph, and display its result."""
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
