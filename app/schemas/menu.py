"""Schemas for menu management and personalization."""
from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel


class MenuItem(BaseModel):
    id: int
    title: str
    path: str
    locale_key: str
    icon: Optional[str] = None
    children: List["MenuItem"] = []
    permissions: list[str] = []


class MenuCreate(BaseModel):
    title: str
    path: str
    locale_key: str
    icon: Optional[str] = None
    parent_id: Optional[int] = None
    permissions: list[str] = []


class MenuUpdate(BaseModel):
    title: Optional[str] = None
    path: Optional[str] = None
    locale_key: Optional[str] = None
    icon: Optional[str] = None
    permissions: Optional[list[str]] = None


class MenuOptimization(BaseModel):
    recommended: list[int]
    rationale: str
