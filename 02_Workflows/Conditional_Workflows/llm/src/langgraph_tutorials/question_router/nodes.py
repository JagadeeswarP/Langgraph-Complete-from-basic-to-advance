"""LLM-backed nodes and routing function for the question router."""

import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from .state import ChatState, RouteDecision


def get_model() -> ChatOpenAI:
    """Create the chat model from environment configuration."""
    load_dotenv()
    if not os.getenv("OPENAI_API_KEY"):
        raise EnvironmentError("Set OPENAI_API_KEY in your .env file.")
    return ChatOpenAI(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0,
    )


def classify_question(state: ChatState) -> dict:
    """Classify the question and return the category state update."""
    classifier = get_model().with_structured_output(RouteDecision)
    decision = classifier.invoke(
        [
            (
                "system",
                "Classify the question. Use technical for coding, software, AI, "
                "or engineering; career for jobs, resumes, interviews, or "
                "professional growth; otherwise use general.",
            ),
            ("human", state["question"]),
        ]
    )
    return {"category": decision.category}


def choose_route(state: ChatState) -> str:
    """Return the category key used by the conditional-edge mapping."""
    return state["category"]


def _answer(question: str, system_prompt: str) -> str:
    """Call the chat model with the instruction for the selected category."""
    response = get_model().invoke([("system", system_prompt), ("human", question)])
    return response.content


def answer_technical(state: ChatState) -> dict:
    return {"answer": _answer(state["question"], "Answer as a clear software engineering tutor. Be accurate and explain concepts.")}


def answer_career(state: ChatState) -> dict:
    return {"answer": _answer(state["question"], "Answer as a practical software engineering career mentor. Be specific and realistic.")}


def answer_general(state: ChatState) -> dict:
    return {"answer": _answer(state["question"], "Answer the user's question clearly, accurately, and directly.")}
