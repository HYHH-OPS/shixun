"""Chat endpoints with AI assistance placeholders."""
from __future__ import annotations

from datetime import datetime
from typing import List

from fastapi import APIRouter

from app import config
from app.schemas.chat import AIAction, ChatThread, Message

router = APIRouter()

THREADS: List[ChatThread] = [
    ChatThread(
        id=1,
        participants=["admin", "analyst"],
        messages=[Message(sender="admin", content="Welcome", timestamp=datetime.utcnow())],
    )
]


@router.get("/chat/threads", response_model=List[ChatThread])
async def list_threads() -> List[ChatThread]:
    """Return available chat threads."""

    return THREADS


@router.post("/chat/threads/{thread_id}/message", response_model=ChatThread)
async def post_message(thread_id: int, sender: str, content: str) -> ChatThread:
    """Append a message to a thread."""

    for idx, thread in enumerate(THREADS):
        if thread.id == thread_id:
            thread.messages.append(Message(sender=sender, content=content, timestamp=datetime.utcnow()))
            THREADS[idx] = thread
            return thread
    raise ValueError("Thread not found")


@router.post("/chat/ai/action", response_model=AIAction)
async def ai_action(command: str, parameter: str) -> AIAction:
    """Allow @AI commands to execute simple tasks."""

    if not config.settings.enable_ai_conversational_agent:
        return AIAction(command=command, parameters={"parameter": parameter}, result="AI agent disabled")
    # placeholder branching for different actions
    result = ""
    if command == "weather":
        result = "Sunny"
    elif command == "report":
        result = "Generated report stub"
    else:
        result = "Command executed"
    return AIAction(command=command, parameters={"parameter": parameter}, result=result)
