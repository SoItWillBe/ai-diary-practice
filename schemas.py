from typing import Literal

from pydantic import BaseModel, Field

class Emotion(BaseModel):
    name: Literal[
        "admiration",
        "amusement",
        "anger",
        "annoyance",
        "approval",
        "caring",
        "confusion",
        "curiosity",
        "desire",
        "disappointment",
        "disapproval",
        "disgust",
        "embarrassment",
        "excitement",
        "fear",
        "gratitude",
        "grief",
        "joy",
        "love",
        "nervousness",
        "optimism",
        "pride",
        "realization",
        "relief",
        "remorse",
        "sadness",
        "surprise",
        "neutral",
        "other",
        "unknown"
    ] = Field(description="Identified emotion")
    intensity: float = Field(description="Strength of the emotion", ge=0, le=1)
    confidence: float = Field(description="Estimated confidence in the classification", ge=0, le=1)
    description: str = Field(description="Explanation of the identified emotion")
    evidence: list[str] = Field(description="Relevant excerpts from the user's message")


class OutputMessage(BaseModel):
    summary: str = Field(description= "Provide a concise and objective summary of the user's message, "
        "highlighting key events, concerns, experiences, and expressed feelings. "
        "Avoid assumptions, judgments, and unsupported interpretations.",
    max_length=320)

    mood: str = Field(description="Infer the user's overall mood based on the message.", max_length=50)
    emotions: list[Emotion] = Field(description="Identify emotions expressed or reasonably inferred from "
        "the user's message, supported by textual evidence.")
    positive_factors: list[str] = Field(description="Identify events, circumstances, thoughts, or behaviors "
        "that may positively contribute to the user's emotional state.")
    negative_factors: list[str] = Field(description="Identify events, circumstances, thoughts, or behaviors "
        "that may negatively contribute to the user's emotional state.")
    suggestion: str | None = Field(description="Provide a personalized, constructive, and actionable suggestion "
        "only when it is relevant and supported by the diary entry. "
        "Avoid generic advice, unsupported assumptions, and medical "
        "or psychological diagnoses. "
        "Return null when no suggestion is warranted.",
    max_length=400)


class InputMessage(BaseModel):
    message: str = Field(description="Message of the user")
