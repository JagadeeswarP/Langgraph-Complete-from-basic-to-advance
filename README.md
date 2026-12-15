# LangGraph: Complete from Basic to Advanced

A structured, testable learning repository. Each example is organized as an importable Python package with separate state, node, graph, and application-entry modules.

## Repository layout

```text
.
├── src/
│   └── langgraph_tutorials/
│       ├── quadratic_equation/
│       │   ├── state.py
│       │   ├── nodes.py
│       │   ├── graph.py
│       │   ├── main.py
│       │   └── __init__.py
│       └── question_router/
│           ├── state.py
│           ├── nodes.py
│           ├── graph.py
│           ├── main.py
│           └── __init__.py
├── tests/
│   └── test_quadratic_equation.py
├── 02_Workflows/Conditional_Workflows/
├── pyproject.toml
├── .env.example
└── .gitignore
```

## Learning roadmap

1. Fundamentals — state, nodes, edges, graph compilation, and invocation.
2. Workflows — sequential, parallel, and conditional workflows.
3. Agents — tool calling, agent loops, and decision-making.
4. Memory — short-term and long-term memory.
5. RAG — retrieval-augmented generation.
6. Advanced — persistence, streaming, human-in-the-loop, and multi-agent systems.

## Setup

Python 3.10 or newer is required.

```bash
python -m venv .venv
# Activate the environment, then install the core package and test tools:
pip install -e ".[dev]"
```

Run the non-LLM example and tests:

```bash
quadratic-workflow
pytest
```

Install optional LLM dependencies:

```bash
pip install -e ".[llm]"
```

Copy `.env.example` to `.env`, add your API key, and run `question-router`. Never commit your real `.env` file or API key.

## Conditional workflows

Read [the theory](02_Workflows/Conditional_Workflows/About_Conditional_Workflows.md), then the [non-LLM guide](02_Workflows/Conditional_Workflows/non_llm/README.md) and [LLM guide](02_Workflows/Conditional_Workflows/llm/README.md).
