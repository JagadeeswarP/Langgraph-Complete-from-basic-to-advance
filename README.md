# LangGraph: Complete from Basic to Advanced

A structured, hands-on learning repository for LangGraph, progressing from fundamentals to advanced agentic workflows.

## Learning roadmap

1. **Fundamentals** — graph concepts, state, nodes, edges, and compilation.
2. **Workflows** — sequential, parallel, and conditional workflows.
3. **Agents** — tool-calling agents and agent loops.
4. **Memory** — short-term and long-term memory.
5. **RAG** — retrieval-augmented generation.
6. **Advanced** — human-in-the-loop, persistence, streaming, and multi-agent systems.

## Repository organization

Each topic is self-contained inside its own folder under the relevant learning section. A topic folder can include its theory, modular `src/` package, tests, `pyproject.toml`, environment template, and setup instructions.

### Current topic: Conditional Workflows

All files for this workflow topic are located in:

`02_Workflows/Conditional_Workflows/`

Start with the [Conditional Workflows guide](02_Workflows/Conditional_Workflows/README.md). It includes:
- Theory and Mermaid diagrams.
- A non-LLM quadratic-equation workflow.
- An LLM-powered question-routing workflow.
- Modular source code split into state, nodes, graph, and main modules.
- Automated tests, dependencies, and environment configuration.

**Important:** Run setup and installation commands from inside the topic folder, not from the repository root. See that folder's README for exact commands.

## Contribution and learning approach

For every new topic, keep its implementation, tests, dependencies, and topic-specific configuration together. This keeps examples isolated and avoids mixing dependencies across unrelated workflows.
