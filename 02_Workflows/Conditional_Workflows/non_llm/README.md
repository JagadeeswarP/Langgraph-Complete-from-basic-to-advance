# Non-LLM Conditional Workflow — Quadratic Equation

The executable source, tests, and project configuration are all inside the parent `Conditional_Workflows/` folder. The source is organized as a modular Python package.

## Project files

```text
Conditional_Workflows/
├── src/langgraph_tutorials/quadratic_equation/
│   ├── __init__.py
│   ├── state.py
│   ├── nodes.py
│   ├── graph.py
│   └── main.py
├── tests/test_quadratic_equation.py
└── pyproject.toml
```

## Setup and run

Run these commands from the `02_Workflows/Conditional_Workflows` directory:

```bash
python -m venv .venv
```

Activate the environment.

**Windows PowerShell**
```powershell
.venv\\Scripts\\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install the package and test dependency:

```bash
pip install -e ".[dev]"
```

Run the CLI:

```bash
quadratic-workflow
```

Or:

```bash
python -m langgraph_tutorials.quadratic_equation.main
```

Run tests:

```bash
pytest
```

## Understand every file

### 1. `state.py` — shared graph state

`QuadraticState` is a `TypedDict` describing data that nodes can read and update: coefficients `a`, `b`, `c`, the discriminant, calculated roots, and a result message. `total=False` allows nodes to add fields progressively.

### 2. `nodes.py` — node and routing functions

Each node receives the current state and returns a dictionary containing state updates.

- `calculate_discriminant`: calculates D = b² - 4ac.
- `route_by_discriminant`: returns a route key for positive, zero, or negative D. This is a routing function, not a graph node.
- `calculate_two_real_roots`: calculates two distinct real roots.
- `calculate_repeated_root`: calculates the repeated real root.
- `calculate_complex_roots`: calculates complex conjugate roots.

### 3. `graph.py` — graph construction

Creates `StateGraph(QuadraticState)`, registers nodes, connects `START` to the discriminant node, uses `add_conditional_edges` to choose a branch, connects each branch to `END`, and compiles the graph. It also exposes `solve_quadratic`, which validates the coefficient and invokes the graph.

### 4. `main.py` — application entry point

Reads coefficients, converts them to floats, calls `solve_quadratic`, and prints the discriminant, message, and roots. The main guard prevents the CLI from running when the module is imported.

### 5. `__init__.py` — package interface

Exports the graph-building and solve functions as the package's public interface.

### 6. `tests/test_quadratic_equation.py` — automated tests

Covers all three discriminant branches and checks that a zero leading coefficient is rejected.

## Execution examples and expected outputs

### Example A — two distinct real roots

Input: `a=1, b=-5, c=6`

```text
Discriminant: 1.0
The equation has two distinct real roots.
Root 1: 3
Root 2: 2
```

Route: `START → calculate_discriminant → two_real_roots → END`.

### Example B — repeated real root

Input: `a=1, b=2, c=1`

```text
Discriminant: 0.0
The equation has one repeated real root.
Root 1: -1
Root 2: -1
```

Route: `START → calculate_discriminant → repeated_root → END`.

### Example C — complex conjugate roots

Input: `a=1, b=2, c=5`

```text
Discriminant: -16.0
The equation has two complex conjugate roots.
Root 1: (-1+2j)
Root 2: (-1-2j)
```

Route: `START → calculate_discriminant → complex_roots → END`.

### Example D — invalid equation

Input: `a=0, b=2, c=1`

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
