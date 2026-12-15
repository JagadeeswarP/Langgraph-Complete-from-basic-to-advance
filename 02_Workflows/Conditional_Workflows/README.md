# Conditional Workflows in LangGraph

This module demonstrates conditional routing in two working examples.

## Folder layout

```text
Conditional_Workflows/
├── About_Conditional_Workflows.md
├── non_llm/
│   ├── main.py
│   ├── requirements.txt
│   └── README.md
├── llm/
│   ├── main.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── .gitignore
│   └── README.md
└── README.md
```

## Implementations

### 1. Non-LLM — quadratic equation solver

Uses Python mathematics to calculate the discriminant and conditionally route to one of three nodes: two real roots, one repeated root, or complex roots.

Start here. No API key is needed. Follow the line-by-line explanation and sample runs in [non_llm/README.md](non_llm/README.md).

### 2. LLM — question category router

Uses an OpenAI chat model to classify a question as technical, career, or general, then routes it to the corresponding answer node. See [llm/README.md](llm/README.md) for setup, code walkthrough, and representative runs.

## Learning order

1. Read [About_Conditional_Workflows.md](About_Conditional_Workflows.md) for the concepts.
2. Run the non-LLM example and trace the state through each node.
3. Run the LLM example after configuring your API key.
4. Compare deterministic Python routing with model-based classification.
