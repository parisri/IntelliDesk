
from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.services.chat_service import get_chat_service


router = APIRouter(
    prefix="/api/chat",
    tags=["Chat"],
)


class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=5000,
    )

    history: list[dict[str, str]] = Field(
        default_factory=list,
    )


class ChatResponse(BaseModel):
    question: str
    answer: str
    evidence: list[dict[str, str]]
    evidence_count: int


@router.get("/status")
def chat_status():
    return {
        "message": "Chat route is ready",
        "service": "IntelliDesk AI Chat",
    }


@router.post(
    "/ask",
    response_model=ChatResponse,
)
def ask_chatbot(
    request: ChatRequest,
):
    try:
        chat_service = get_chat_service()

        result = chat_service.ask(
            question=request.question,
            history=request.history,
        )

        return ChatResponse(**result)

    except (ValueError, TypeError) as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        ) from exc

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Chatbot request failed: {str(exc)}",
        ) from exc
