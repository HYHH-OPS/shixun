"""Report generation, versioning, and AI summarization endpoints."""
from __future__ import annotations

from datetime import datetime
from typing import List

from fastapi import APIRouter, HTTPException, status

from app import config
from app.schemas.report import Report, ReportCreate, ReportFilter, ReportQuality, ReportSummary

router = APIRouter()

REPORTS: List[Report] = [
    Report(id=1, title="Weekly Data", category="analytics", created_at=datetime.utcnow(), version="1.0.0", owner="admin"),
]


@router.get("/reports", response_model=List[Report])
async def list_reports(filters: ReportFilter | None = None) -> List[Report]:
    """List reports with lightweight filtering."""

    if filters and filters.category:
        return [report for report in REPORTS if report.category == filters.category]
    return REPORTS


@router.post("/reports", response_model=Report, status_code=status.HTTP_201_CREATED)
async def create_report(payload: ReportCreate) -> Report:
    """Create and store a new report version."""

    report_id = max([r.id for r in REPORTS], default=0) + 1
    report = Report(
        id=report_id,
        title=payload.title,
        category=payload.category,
        created_at=datetime.utcnow(),
        version="1.0.0",
        owner="system",
    )
    REPORTS.append(report)
    return report


@router.get("/reports/{report_id}", response_model=Report)
async def get_report(report_id: int) -> Report:
    """Retrieve report metadata."""

    report = next((r for r in REPORTS if r.id == report_id), None)
    if not report:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Report not found")
    return report


@router.get("/reports/{report_id}/summary", response_model=ReportSummary)
async def summarize_report(report_id: int) -> ReportSummary:
    """Return AI-generated summary stub."""

    if not config.settings.enable_ai_reporting:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="AI reporting disabled")
    return ReportSummary(report_id=report_id, summary="Key findings: revenue up, churn down.")


@router.get("/reports/{report_id}/quality", response_model=ReportQuality)
async def quality_report(report_id: int) -> ReportQuality:
    """AI quality evaluation placeholder."""

    return ReportQuality(readability=0.9, freshness=0.8, suggestions=["Add appendix for raw data", "Update figures weekly"])


@router.get("/reports/{report_id}/download")
async def download_report(report_id: int) -> dict[str, str]:
    """Provide a URL to a PDF export."""

    await get_report(report_id)
    return {"url": f"https://example.com/reports/{report_id}.pdf"}
