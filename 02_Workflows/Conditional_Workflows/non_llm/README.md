# Non-LLM Conditional Workflow — Quadratic Equation Solver

This is a standalone Python project. It demonstrates conditional routing using deterministic Python logic, without an LLM or API key.

## Project structure

```text
non_llm/
├── src/
│   └── langgraph_tutorials/
│       └── quadratic_equation/
│           ├── __init__.py
│           ├── state.py
│           ├── nodes.py
│           ├── graph.py
│           └── main.py
├── tests/
│   └── test_quadratic_equation.py
├── pyproject.toml
└── README.md
```

## Install and run

Run these commands from this `non_llm/` directory:

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell:** ` .venv\\Scripts\\Activate.ps1 `

**macOS/Linux:** `source .venv/bin/activate`

Install:

```bash
pip install -e ".[dev]"
```

Run:

```bash
quadratic-workflow
```

Run tests:

```bash
pytest
```

## Understand every file

### `state.py` — shared state

Defines `QuadraticState`, the typed structure passed between graph nodes. It stores coefficients `a`, `b`, `c`, the discriminant, roots, and a result message. `total=False` allows nodes to add fields progressively.

### `nodes.py` — node functions and routing

- `calculate_discriminant` computes D = b² - 4ac and returns a state update.
- `route_by_discriminant` is a routing function, not a graph node. It returns the route key for positive, zero, or negative D.
- `calculate_two_real_roots` applies the quadratic formula for D > 0.
- `calculate_repeated_root` calculates the repeated root for D = 0.
- `calculate_complex_roots` calculates conjugate roots for D < 0.

Each node returns a dictionary. LangGraph merges that update into the shared state.

### `graph.py` — graph construction

Creates a `StateGraph`, registers the calculation nodes, connects `START` to the discriminant node, and uses `add_conditional_edges` to select the correct branch. Each branch connects to `END`. `build_graph()` compiles the graph; `solve_quadratic()` validates input and invokes it.

### `main.py` — entry point

Reads the coefficients, invokes the workflow, and prints the discriminant, explanation, and roots. The main guard ensures the CLI runs only when this module is executed directly.

### `__init__.py` — package interface

Exports the public graph-building and solve functions.

### `tests/test_quadratic_equation.py` — automated tests

Checks all three discriminant branches and verifies that `a = 0` is rejected.

## Execution examples

**Two distinct real roots** — input `a=1, b=-5, c=6`:

```text
Discriminant: 1.0
The equation has two distinct real roots.
Root 1: 3
Root 2: 2
```

Route: `START → calculate_discriminant → two_real_roots → END`.

**Repeated real root** — input `a=1, b=2, c=1`:

```text
Discriminant: 0.0
The equation has one repeated real root.
Root 1: -1
Root 2: -1
```

Route: `START → calculate_discriminant → repeated_root → END`.

**Complex roots** — input `a=1, b=2, c=5`:

```text
Discriminant: -16.0
The equation has two complex conjugate roots.
Root 1: (-1+2j)
Root 2: (-1-2j)
```

Route: `START → calculate_discriminant → complex_roots → END`.

**Invalid equation** — input `a=0, b=2, c=1`:

```text
Input error: Coefficient 'a' must not be zero for a quadratic equation.
```

## Workflow diagram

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
