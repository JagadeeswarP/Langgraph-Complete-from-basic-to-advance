# LLM-Powered Conditional Workflow — Question Router

The executable source and project configuration are inside the parent `Conditional_Workflows/` folder. The workflow uses an LLM to classify a question and LangGraph routes it to a category-specific answer node.

## Project files

```text
Conditional_Workflows/
├── src/langgraph_tutorials/question_router/
│   ├── __init__.py
│   ├── state.py
│   ├── nodes.py
│   ├── graph.py
│   └── main.py
├── .env.example
└── pyproject.toml
```

## Setup and run

Run from `02_Workflows/Conditional_Workflows`:

```bash
python -m venv .venv
pip install -e ".[llm]"
```

Activate the environment, copy `.env.example` to `.env`, and configure:

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

Never commit `.env`; the local gitignore excludes it.

Run:

```bash
question-router
```

Or:

```bash
python -m langgraph_tutorials.question_router.main
```

## Understand every file

### 1. `state.py` — state and structured output schema

- `Category` restricts categories to `technical`, `career`, or `general`.
- `RouteDecision` is a Pydantic model that validates the classifier's structured response.
- `ChatState` defines the question, selected category, and generated answer.

### 2. `nodes.py` — LLM nodes and routing function

- `get_model` loads environment variables, checks the API key, and creates the chat model.
- `classify_question` uses structured output and returns the selected category.
- `choose_route` returns the category key for conditional routing.
- The three answer nodes call the model with different category-specific instructions.
- `_answer` keeps shared model invocation logic in one place.

### 3. `graph.py` — conditional graph

Registers the classification and answer nodes, connects `START` to classification, routes with `add_conditional_edges`, connects each answer node to `END`, and compiles the graph.

### 4. `main.py` — application entry point

Reads a question, rejects empty input, invokes the graph, and prints the detected category and answer.

### 5. `__init__.py` — package interface

Exports `build_graph` as the public graph-construction function.

## Workflow diagram

```mermaid
flowchart TD
    A([START]) --> B[classify_question — LLM]
    B --> C{choose_route}
    C -->|technical| D[answer_technical]
    C -->|career| E[answer_career]
    C -->|general| F[answer_general]
    D --> G([END])
    E --> G
    F --> G
```

## Representative execution examples

The exact answer text is model-generated and may vary.

- Question: `How does a Python decorator work?` → category: `technical`.
- Question: `How should I prepare for a software engineering interview?` → category: `career`.
- Question: `Why is the sky blue?` → category: `general`.

## Production considerations

This is a learning implementation. A production service should additionally consider model-call retries and timeouts, structured-output validation failures, fallback routing, observability, rate limits, and tests with a mocked model. Classification and answer generation each make a model call.
