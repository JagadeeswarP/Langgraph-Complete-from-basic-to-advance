# Conditional Workflows in LangGraph

## 1. What is a conditional workflow?

A conditional workflow is a graph in which the next node is selected at runtime based on the current state or the result of a previous node.

Unlike a fixed sequential workflow, a conditional workflow can take different paths for different inputs.

For example, a quadratic-equation solver calculates the discriminant and chooses a path:

- `D > 0`: two distinct real roots.
- `D = 0`: one repeated real root.
- `D < 0`: complex roots.

## 2. Core LangGraph building blocks

- **State:** shared data carried through graph execution.
- **Node:** a Python function that reads state and returns state updates.
- **Conditional edge:** a routing function that chooses the next node.
- **StateGraph:** the builder used to define the graph.
- **START / END:** special graph entry and exit markers.

A routing function returns a route key. A mapping connects that key to the destination node.

## 3. High-level execution flow

```mermaid
flowchart TD
    A([START]) --> B[Calculate discriminant]
    B --> C{Discriminant}
    C -->|D > 0| D[Calculate two real roots]
    C -->|D = 0| E[Calculate repeated root]
    C -->|D < 0| F[Calculate complex roots]
    D --> G([END])
    E --> G
    F --> G
```

## 4. How conditional routing works

1. A node executes and returns an update to the graph state.
2. LangGraph makes the updated state available to the routing function.
3. The routing function evaluates a condition.
4. It returns a route key.
5. The conditional-edge mapping selects the next node.
6. The selected node runs, and execution continues until an exit is reached.

The routing function decides **where execution goes**. It does not need to perform the work of the destination node.

## 5. Conditional workflow vs. sequential workflow

| Sequential workflow | Conditional workflow |
|---|---|
| Follows a predetermined path | Chooses a path at runtime |
| Uses normal edges for fixed transitions | Uses conditional edges for decisions |

## 6. Where conditional workflows are useful

- Routing a support request by category.
- Sending a document to different processing paths based on its type.
- Choosing whether a RAG system should retrieve more context or generate an answer.
- Validating input and directing invalid data to an error-handling path.
- Selecting an approval or escalation path.

## 7. Important design points

- Make routing conditions explicit and deterministic where possible.
- Ensure every possible route has a valid destination.
- Keep decision logic separate from destination-node work.
- Validate edge cases, including missing or unexpected state values.
- Avoid creating branches that can never be reached.

## 8. Implementations in this topic

This topic has exactly **three items at its root**: this theory file and two implementation folders.

```text
Conditional_Workflows/
│
├── About_Conditional_Workflows.md
│
├── non_llm/
│   ├── src/
│   │   └── langgraph_tutorials/
│   │       └── quadratic_equation/
│   │           ├── __init__.py
│   │           ├── state.py
│   │           ├── nodes.py
│   │           ├── graph.py
│   │           └── main.py
│   ├── tests/
│   │   └── test_quadratic_equation.py
│   ├── pyproject.toml
│   └── README.md
│
└── llm/
    ├── src/
    │   └── langgraph_tutorials/
    │       └── question_router/
    │           ├── __init__.py
    │           ├── state.py
    │           ├── nodes.py
    │           ├── graph.py
    │           └── main.py
    ├── .env.example
    ├── .gitignore
    ├── pyproject.toml
    └── README.md
```

### `non_llm/` — deterministic conditional routing

Implements a quadratic-equation solver. Python calculates the discriminant and routes to the correct root-calculation node. No LLM or API key is needed.

### `llm/` — LLM-powered conditional routing

Implements a question router. An LLM classifies a question, then LangGraph routes it to a technical, career, or general response node.

Each implementation folder contains its **own source code, project dependencies, run instructions, and README**. Its README explains the code file by file, shows execution examples and expected results, and includes a Mermaid workflow diagram. GitHub renders these diagrams directly in the README, so they act as visual documentation without requiring separate image files.

## 9. Recommended learning order

1. Study this theory file.
2. Open `non_llm/README.md` and understand the deterministic example.
3. Run the non-LLM workflow and its tests.
4. Open `llm/README.md` and study model-based classification.
5. Compare how the routing decision is made in the two implementations.
