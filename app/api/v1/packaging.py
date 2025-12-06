"""System packaging endpoints covering deployment automation."""
from __future__ import annotations

from fastapi import APIRouter

from app.schemas.packaging import DeploymentPlan, PackagingRequest, PackagingResult

router = APIRouter()


@router.post("/packaging/plan", response_model=DeploymentPlan)
async def plan_deployment(target: str, mode: str = "cloud") -> DeploymentPlan:
    """Return a deployment plan suggestion."""

    steps = ["Install dependencies", "Configure environment", "Deploy services"]
    if mode == "hybrid":
        steps.append("Connect VPN and sync secrets")
    return DeploymentPlan(target=target, mode=mode, steps=steps)


@router.post("/packaging/build", response_model=PackagingResult)
async def build_package(payload: PackagingRequest) -> PackagingResult:
    """Produce executable and web bundles."""

    bundle_path = f"dist/{payload.os}/bundle.tar.gz"
    notes = "Includes web frontend" if payload.include_web else "CLI only"
    return PackagingResult(bundle_path=bundle_path, checksum="abc123", notes=notes)
