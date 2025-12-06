"""Schemas for AI-driven analytics and queries."""
from __future__ import annotations

from typing import List

from pydantic import BaseModel


class AnalysisRequest(BaseModel):
    question: str
    dataset: str


class AnalysisResponse(BaseModel):
    answer: str
    charts: List[str]


class AnomalyDetection(BaseModel):
    anomalies: List[str]
    recommendations: List[str]


class DataCleaningResult(BaseModel):
    removed_records: int
    corrections: int
    notes: str
