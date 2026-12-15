# Conditional Workflows in LangGraph

This topic contains **two separate, self-contained implementations** of conditional workflows. Each implementation has its own source package, entry point, dependencies, and setup instructions.

## Correct project structure

```text
Conditional_Workflows/
├── About_Conditional_Workflows.md
├── README.md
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
    ├── pyproject.toml
    └── README.md
```

## Why are there two folders?

| Folder | Purpose | Example |
|---|---|---|
| `non_llm/` | Learn conditional routing using deterministic Python logic | Quadratic equation solver |
| `llm/` | Learn conditional routing where an LLM decides the category | LLM question router |

**Each folder is an independent Python project.** Its dependencies and installation commands are isolated from the other implementation.

## Learning order

1. Read [About Conditional Workflows](About_Conditional_Workflows.md).
2. Complete the [non-LLM implementation](non_llm/README.md) first.
3. Then study the [LLM implementation](llm/README.md).
4. Compare how the routing decision is produced in each implementation.

Run installation commands from inside the respective `non_llm/` or `llm/` directory. Do not install both projects from this topic's parent directory.
