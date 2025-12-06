"""Crawler orchestration with AI-assisted optimization hooks."""
from __future__ import annotations

from datetime import datetime, timedelta
from typing import List

from fastapi import APIRouter, HTTPException, status

from app import config
from app.schemas.crawler import CrawlResult, CrawlTask, CrawlerOptimization, DataSource

router = APIRouter()

SOURCES: List[DataSource] = [
    DataSource(id=1, name="News API", source_type="api", connection="https://example.com/news"),
    DataSource(id=2, name="Finance Site", source_type="website", connection="https://example.com/finance"),
]
TASKS: List[CrawlTask] = [
    CrawlTask(id=1, source_id=1, schedule="0 * * * *", priority=5, status="scheduled"),
]


@router.get("/crawlers/sources", response_model=List[DataSource])
async def list_sources() -> List[DataSource]:
    """List configured data sources."""

    return SOURCES


@router.post("/crawlers/sources", response_model=DataSource, status_code=status.HTTP_201_CREATED)
async def create_source(source: DataSource) -> DataSource:
    """Register a new crawler data source."""

    SOURCES.append(source)
    return source


@router.get("/crawlers/tasks", response_model=List[CrawlTask])
async def list_tasks() -> List[CrawlTask]:
    """Return configured crawler tasks."""

    return TASKS


@router.post("/crawlers/tasks", response_model=CrawlTask, status_code=status.HTTP_201_CREATED)
async def create_task(task: CrawlTask) -> CrawlTask:
    """Add a scheduled crawler task with priority."""

    TASKS.append(task)
    return task


@router.get("/crawlers/tasks/{task_id}", response_model=CrawlTask)
async def get_task(task_id: int) -> CrawlTask:
    """Retrieve a crawler task by identifier."""

    task = next((t for t in TASKS if t.id == task_id), None)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@router.get("/crawlers/tasks/{task_id}/test", response_model=CrawlResult)
async def test_task(task_id: int) -> CrawlResult:
    """Run a synthetic test capturing performance metrics."""

    task = await get_task(task_id)
    now = datetime.utcnow()
    metrics = task_metrics(task_id)
    return CrawlResult(task_id=task.id, started_at=now, finished_at=now + timedelta(minutes=1), metrics=metrics)


def task_metrics(task_id: int):
    return {"success_rate": 0.98, "speed": 123.4, "accuracy": 0.95}


@router.get("/crawlers/ai/optimize", response_model=CrawlerOptimization)
async def optimize_crawlers(task_id: int) -> CrawlerOptimization:
    """AI suggests crawling cadence and anomaly notes."""

    if not config.settings.enable_ai_crawler_optimizer:
        return CrawlerOptimization(strategy="none", suggested_frequency="", anomalies=[])
    return CrawlerOptimization(
        strategy="adaptive throttling", suggested_frequency="*/30 * * * *", anomalies=["reduced throughput detected"]
    )
