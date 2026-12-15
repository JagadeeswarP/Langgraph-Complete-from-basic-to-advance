# Conditional Workflows in LangGraph

This module teaches conditional routing through two implementations: one without an LLM and one with an LLM.

## Folder layout

```text
Conditional_Workflows/
├── About_Conditional_Workflows.md
├── non_llm/
│   └── .gitkeep
├── llm/
│   └── .gitkeep
└── README.md
```

## Implementations

### 1. Non-LLM
A quadratic-equation solver calculates the discriminant and routes to the appropriate branch:
- Positive discriminant
- Zero discriminant
- Negative discriminant

### 2. LLM
An LLM-powered conditional workflow will be added here. Its implementation will document the model, configuration, prompt, execution flow, and expected output.

## Prerequisites

- Python 3.10+
- Basic Python knowledge
- Basic familiarity with LangGraph concepts

## Learning order

1. Read `About_Conditional_Workflows.md`.
2. Study the non-LLM implementation.
3. Study the LLM implementation.
4. Compare routing logic and state flow in both examples.
