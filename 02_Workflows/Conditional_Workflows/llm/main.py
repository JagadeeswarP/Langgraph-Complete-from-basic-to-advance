"""LLM-powered conditional workflow that routes questions by topic."""

import os
from typing import Literal, TypedDict

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
from langgraph.graph import END, START, StateGraph


load_dotenv()


class RouteDecision(BaseModel):
    """Structured routing decision returned by the classifier model."""

    category: Literal["technical", "career", "general"] = Field(
        description="Choose technical for programming/AI/engineering questions, "
        "career for jobs/interviews/resumes, otherwise general."
    )


class ChatState(TypedDict, total=False):
    """Information shared by the workflow nodes."""

    question: str
    category: str
    answer: str


api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise EnvironmentError("Set OPENAI_API_KEY in your .env file.")

model = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
    temperature=0,
    api_key=api_key,
)

router_model = model.with_structured_output(RouteDecision)


def classify_question(state: ChatState) -> dict:
    """Ask the LLM to classify the user's question into a route."""
    decision = router_model.invoke(
        [
            (
                "system",
                "Classify the user's question. Use technical for coding, "
                "software, AI, or engineering; career for jobs, resumes, "
                "interviews, or professional growth; general for everything else.",
            ),
            ("human", state["question"]),
        ]
    )
    return {"category": decision.category}


def choose_route(state: ChatState) -> str:
    """Return the category key selected by the classifier."""
    return state["category"]


def answer_technical(state: ChatState) -> dict:
    """Generate an answer for a technical question."""
    response = model.invoke(
        [
            ("system", "Answer as a clear software engineering tutor. Explain concepts accurately."),
            ("human", state["question"]),
        ]
    )
    return {"answer": response.content}


def answer_career(state: ChatState) -> dict:
    """Generate an answer for a career-related question."""
    response = model.invoke(
        [
            ("system", "Answer as a practical software engineering career mentor. Be specific and realistic."),
            ("human", state["question"]),
        ]
    )
    return {"answer": response.content}


def answer_general(state: ChatState) -> dict:
    """Generate an answer for a general question."""
    response = model.invoke(
        [
            ("system", "Answer the user's question clearly, accurately, and directly."),
            ("human", state["question"]),
        ]
    )
    return {"answer": response.content}


def build_graph():
    """Build and compile the LLM-powered conditional graph."""
    graph = StateGraph(ChatState)

    graph.add_node("classify", classify_question)
    graph.add_node("technical", answer_technical)
    graph.add_node("career", answer_career)
    graph.add_node("general", answer_general)

    graph.add_edge(START, "classify")
    graph.add_conditional_edges(
        "classify",
        choose_route,
        {
            "technical": "technical",
            "career": "career",
            "general": "general",
        },
    )

    graph.add_edge("technical", END)
    graph.add_edge("career", END)
    graph.add_edge("general", END)

    return graph.compile()


chat_graph = build_graph()


def main() -> None:
    """Read a question, execute the graph, and print the answer."""
    question = input("Ask a question: ").strip()
    if not question:
        print("Please enter a non-empty question.")
        return

    final_state = chat_graph.invoke({"question": question})
    print(f"\nDetected category: {final_state['category']}")
    print(f"\nAnswer:\n{final_state['answer']}")


if __name__ == "__main__":
    main()
