"""Schemas for report lifecycle management."""
from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class Report(BaseModel):
    id: int
    title: str
    category: str
    created_at: datetime
    version: str
    owner: str


class ReportCreate(BaseModel):
    title: str
    category: str
    content: str


class ReportFilter(BaseModel):
    category: Optional[str] = None
    start: Optional[datetime] = None
    end: Optional[datetime] = None
    report_type: Optional[str] = None


class ReportSummary(BaseModel):
    report_id: int
    summary: str


class ReportQuality(BaseModel):
    readability: float
    freshness: float
    suggestions: list[str]
