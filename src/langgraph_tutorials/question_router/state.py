"""State schema and structured classifier output."""

from typing import Literal, TypedDict

from pydantic import BaseModel, Field


Category = Literal["technical", "career", "general"]


class RouteDecision(BaseModel):
    """Validated category returned by the classification model."""

    category: Category = Field(
        description=(
            "technical for programming, software, AI, or engineering; "
            "career for jobs, resumes, interviews, or professional growth; "
            "general for other questions."
        )
    )


class ChatState(TypedDict, total=False):
    """Information passed between question-router nodes."""

    question: str
    category: Category
    answer: str
