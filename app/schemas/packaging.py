"""Schemas for deployment packaging and automation."""
from __future__ import annotations

from pydantic import BaseModel


class DeploymentPlan(BaseModel):
    target: str
    mode: str
    steps: list[str]


class PackagingRequest(BaseModel):
    os: str
    include_web: bool = True
    include_cli: bool = True


class PackagingResult(BaseModel):
    bundle_path: str
    checksum: str
    notes: str
