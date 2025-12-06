"""Schemas for crawler orchestration and monitoring."""
from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class DataSource(BaseModel):
    id: int
    name: str
    source_type: str
    connection: str


class CrawlTask(BaseModel):
    id: int
    source_id: int
    schedule: str
    priority: int = 5
    status: str = "idle"


class CrawlMetrics(BaseModel):
    success_rate: float
    speed: float
    accuracy: float


class CrawlResult(BaseModel):
    task_id: int
    started_at: datetime
    finished_at: datetime
    metrics: CrawlMetrics


class CrawlerOptimization(BaseModel):
    strategy: str
    suggested_frequency: str
    anomalies: list[str]
