"""Schemas for dashboard widgets and preferences."""
from __future__ import annotations

from typing import List

from pydantic import BaseModel


class Widget(BaseModel):
    id: int
    title: str
    chart_type: str
    datasource: str
    permissions: list[str] = []


class DashboardView(BaseModel):
    id: int
    name: str
    widgets: List[Widget]


class DashboardRecommendation(BaseModel):
    widgets: List[int]
    forecast: str
