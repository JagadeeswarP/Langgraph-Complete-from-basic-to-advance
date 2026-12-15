# Conditional Workflows in LangGraph

This folder is a **self-contained Python project** for learning conditional workflows. Its source code, tests, dependencies, and environment configuration all live inside this topic folder.

## Complete project structure

```text
Conditional_Workflows/
├── About_Conditional_Workflows.md
├── src/
│   └── langgraph_tutorials/
│       ├── quadratic_equation/
│       │   ├── __init__.py
│       │   ├── state.py
│       │   ├── nodes.py
│       │   ├── graph.py
│       │   └── main.py
│       └── question_router/
│           ├── __init__.py
│           ├── state.py
│           ├── nodes.py
│           ├── graph.py
│           └── main.py
├── tests/
│   └── test_quadratic_equation.py
├── non_llm/
│   └── README.md
├── llm/
│   └── README.md
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

## Implementations

- **Non-LLM:** `src/langgraph_tutorials/quadratic_equation/` contains the quadratic-equation conditional workflow. Start with the [non-LLM guide](non_llm/README.md).
- **LLM:** `src/langgraph_tutorials/question_router/` contains the LLM question classifier and category-based router. See the [LLM guide](llm/README.md).

## Run from this folder

Change directory into `02_Workflows/Conditional_Workflows`, then:

```bash
python -m venv .venv
```

Activate the environment, then install the core package and test dependencies:

```bash
pip install -e ".[dev]"
```

Run the non-LLM example and tests:

```bash
quadratic-workflow
pytest
```

Install LLM dependencies when you're ready:

```bash
pip install -e ".[llm]"
```

Copy `.env.example` to `.env`, add your API key, then run `question-router`. Never commit `.env`.

## Learning order

1. Read [About Conditional Workflows](About_Conditional_Workflows.md).
2. Study the non-LLM example in order: state → nodes → graph → main.
3. Run all three discriminant cases and the automated tests.
4. Study the LLM question router and compare its model-based classification with deterministic routing.
