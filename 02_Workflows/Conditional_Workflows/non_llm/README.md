# Non-LLM Conditional Workflow: Quadratic Equation Solver

This example demonstrates LangGraph conditional routing using only Python mathematics. It does not call an LLM or need an API key.

## 1. Files

- `main.py` — complete executable workflow.
- `requirements.txt` — Python dependency.

## 2. Install and run

Use Python 3.10 or newer.

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install and run:

```bash
pip install -r requirements.txt
python main.py
```

## 3. Understand every part of main.py

### Lines 1–4: imports

- `from math import sqrt` imports the square-root function used by the quadratic formula.
- `TypedDict` lets us describe the keys and value types stored in graph state.
- `START` and `END` mark the graph's entry and exit.
- `StateGraph` is the builder used to define the graph.

### Lines 7–15: state schema

`QuadraticState` describes the shared information moving through the graph:

- `a`, `b`, `c`: coefficients of the equation.
- `discriminant`: calculated value of b² - 4ac.
- `roots`: the calculated roots.
- `result`: a human-readable explanation.

`total=False` means that every key is not required to exist at the beginning. Nodes add values as the graph executes.

### Lines 18–21: calculate_discriminant

The node reads a, b, and c from state, calculates D = b² - 4ac, and returns a dictionary containing the state update. LangGraph merges this update into the graph state.

### Lines 24–33: route_by_discriminant

This is the routing function, not a graph node. It reads the discriminant and returns one route key:

- Positive → `two_real_roots`
- Zero → `repeated_root`
- Negative → `complex_roots`

The returned string must match a key in the conditional-edge mapping.

### Lines 36–48: calculate_two_real_roots

When D is positive, the square root of D is real. The node applies:

`x = (-b ± √D) / (2a)`

It returns both roots and a result message.

### Lines 51–61: calculate_repeated_root

When D is zero, both solutions are the same. The root is `-b / (2a)`. The node returns that value twice to represent the repeated pair.

### Lines 64–79: calculate_complex_roots

When D is negative, `sqrt(-D)` is real and becomes the imaginary component. The two roots have the same real component and opposite imaginary components.

### Lines 82–107: build_graph

1. `StateGraph(QuadraticState)` creates a graph builder using our state schema.
2. `add_node` registers the four Python functions as graph nodes.
3. `add_edge(START, ...)` connects the graph entry to the discriminant calculation.
4. `add_conditional_edges` runs the routing function after the discriminant node and maps each returned key to its destination node.
5. Each calculation node connects to `END`.
6. `compile()` turns the builder into an executable graph.

### Line 110: compile the graph

`quadratic_graph = build_graph()` builds the graph once so it can be invoked whenever a user submits coefficients.

### Lines 113–118: solve_quadratic

This function rejects `a = 0`, because that would not be a quadratic equation. Then `invoke()` starts graph execution with the three coefficients as the initial state. It returns the final state after the selected branch finishes.

### Lines 121–143: main function

- Prints the equation format.
- Reads three coefficients and converts them to floating-point numbers.
- Calls `solve_quadratic`.
- Prints the discriminant, branch message, and roots.
- Catches invalid numeric input and the zero-`a` validation error.

### Lines 146–147: Python entry point

The `if __name__ == "__main__"` guard calls `main()` only when this file is executed directly, not when it is imported by another Python file.

## 4. Execution examples and expected output

### Example A — two distinct real roots

Input:
```text
a = 1
b = -5
c = 6
```

Expected terminal session:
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

Route: `calculate_discriminant → two_real_roots → END`.

### Example B — repeated real root

Input: `a = 1, b = 2, c = 1`

Expected output:
```text
Discriminant: 0.0
The equation has one repeated real root.
Root 1: -1
Root 2: -1
```

Route: `calculate_discriminant → repeated_root → END`.

### Example C — complex roots

Input: `a = 1, b = 2, c = 5`

Expected output:
```text
Discriminant: -16.0
The equation has two complex conjugate roots.
Root 1: (-1+2j)
Root 2: (-1-2j)
```

Route: `calculate_discriminant → complex_roots → END`.

### Example D — invalid quadratic coefficient

Input: `a = 0, b = 2, c = 1`

Expected output:
```text
Input error: Coefficient 'a' must not be zero.
```

## 5. Key learning

The important LangGraph concept is that the routing function returns a key, and `add_conditional_edges` maps that key to a node. The destination node performs the calculation. The routing function only decides which node runs next.
