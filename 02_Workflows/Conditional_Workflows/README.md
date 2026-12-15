# Conditional Workflows in LangGraph

This module demonstrates conditional routing through two modular Python implementations.

## Learning material

- [About Conditional Workflows](About_Conditional_Workflows.md) — concepts, routing, and graph design.
- [Non-LLM implementation guide](non_llm/README.md) — quadratic equation solver, modular source layout, line-by-line file responsibilities, test cases, and expected outputs.
- [LLM implementation guide](llm/README.md) — structured-output classification and category-based answer routing.

## Source package layout

```text
src/langgraph_tutorials/
├── quadratic_equation/
│   ├── __init__.py
│   ├── state.py
│   ├── nodes.py
│   ├── graph.py
│   └── main.py
└── question_router/
    ├── __init__.py
    ├── state.py
    ├── nodes.py
    ├── graph.py
    └── main.py
```

## Recommended learning order

1. Read the theory.
2. Study the non-LLM package: state → nodes → graph → main.
3. Run the examples and tests.
4. Study the LLM package and compare model-based classification with deterministic routing.
