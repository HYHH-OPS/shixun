"""Schemas for chat conversations and AI assistance."""
from __future__ import annotations

from datetime import datetime
from typing import List

from pydantic import BaseModel


class Message(BaseModel):
    sender: str
    content: str
    timestamp: datetime


class ChatThread(BaseModel):
    id: int
    participants: List[str]
    messages: List[Message]


class AIAction(BaseModel):
    command: str
    parameters: dict[str, str]
    result: str | None = None
