# Non-LLM Conditional Workflow — Quadratic Equation

The implementation follows a modular Python package structure. The executable source lives under `src/langgraph_tutorials/quadratic_equation/`; this folder contains the learning guide and examples.

## Project files

```text
src/langgraph_tutorials/quadratic_equation/
├── __init__.py
├── state.py
├── nodes.py
├── graph.py
└── main.py
tests/
└── test_quadratic_equation.py
```

## Setup

From the repository root:

```bash
python -m venv .venv
```

Activate the environment.

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install the project and test dependency:

```bash
pip install -e ".[dev]"
```

Run the application:

```bash
quadratic-workflow
```

Or run the module directly:

```bash
python -m langgraph_tutorials.quadratic_equation.main
```

Run tests:

```bash
pytest
```

## Understand every file

### 1. `state.py` — shared graph state

`QuadraticState` is a `TypedDict` describing the data that nodes can read and update:
- `a`, `b`, `c`: equation coefficients.
- `discriminant`: value of b² - 4ac.
- `roots`: calculated roots.
- `result`: explanatory message.

`total=False` allows the graph to begin with only the coefficients; later nodes add the discriminant, roots, and result.

### 2. `nodes.py` — node and routing functions

Each node is a regular Python function. It receives the current state and returns a dictionary containing only the state updates.

- `calculate_discriminant`: calculates D = b² - 4ac.
- `route_by_discriminant`: returns a route key based on whether D is positive, zero, or negative. This is a routing function, not a graph node.
- `calculate_two_real_roots`: applies the quadratic formula when D > 0.
- `calculate_repeated_root`: calculates the repeated root when D = 0.
- `calculate_complex_roots`: calculates complex conjugate roots when D < 0.

### 3. `graph.py` — graph construction

- Imports the state schema and functions.
- Creates a `StateGraph(QuadraticState)`.
- Registers each calculation function with `add_node`.
- Connects `START` to `calculate_discriminant`.
- Uses `add_conditional_edges` to map the route key to the matching root-calculation node.
- Connects all three branch nodes to `END`.
- Calls `compile()` to create an executable graph.
- Exposes `solve_quadratic`, which validates that a is not zero and invokes the compiled graph with the initial state.

### 4. `main.py` — application entry point

Reads the three coefficients, converts them to floats, calls `solve_quadratic`, and prints the discriminant, result message, and roots. The `if __name__ == "__main__"` guard makes the module executable without running the CLI when it is imported.

### 5. `__init__.py` — package interface

Exports `build_graph` and `solve_quadratic`, allowing other Python modules to import the public workflow API from the package.

### 6. `tests/test_quadratic_equation.py` — automated tests

Tests all three discriminant branches and verifies that a zero leading coefficient is rejected.

## Execution examples

### Example A — two distinct real roots

Input coefficients: `a=1, b=-5, c=6`.

```text
Quadratic Equation Solver: ax² + bx + c = 0
Enter a: 1
Enter b: -5
Enter c: 6

Discriminant: 1.0
The equation has two distinct real roots.
Root 1: 3
Root 2: 2
```

Route: `START → calculate_discriminant → two_real_roots → END`.

### Example B — repeated real root

Input coefficients: `a=1, b=2, c=1`.

```text
Discriminant: 0.0
The equation has one repeated real root.
Root 1: -1
Root 2: -1
```

Route: `START → calculate_discriminant → repeated_root → END`.

### Example C — complex conjugate roots

Input coefficients: `a=1, b=2, c=5`.

```text
Discriminant: -16.0
The equation has two complex conjugate roots.
Root 1: (-1+2j)
Root 2: (-1-2j)
```

Route: `START → calculate_discriminant → complex_roots → END`.

### Example D — invalid equation

Input coefficients: `a=0, b=2, c=1`.

```text
Input error: Coefficient 'a' must not be zero for a quadratic equation.
```

## Conditional graph

```mermaid
flowchart TD
    A([START]) --> B[calculate_discriminant]
    B --> C{route_by_discriminant}
    C -->|D > 0| D[calculate_two_real_roots]
    C -->|D = 0| E[calculate_repeated_root]
    C -->|D < 0| F[calculate_complex_roots]
    D --> G([END])
    E --> G
    F --> G
```
