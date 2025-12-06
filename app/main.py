"""FastAPI entrypoint wiring together all enterprise modules.

This repository provides a compact, API-first skeleton covering the
requirements listed in the assignment. Each router focuses on a single
bounded context (users, menus, crawlers, reports, dashboards, analytics,
chat, and packaging). The implementation uses in-memory stores to keep
this example lightweight while leaving hooks for database or AI service
integration.
"""
from __future__ import annotations

from fastapi import FastAPI

from app import config
from app.api.v1 import analysis, chat, crawler, dashboard, menu, packaging, report, user_center

app = FastAPI(title=config.settings.app_name)

# Router registration keeps the module responsibilities explicit.
app.include_router(user_center.router, prefix=config.settings.api_prefix, tags=["User Center"])
app.include_router(menu.router, prefix=config.settings.api_prefix, tags=["Menu Management"])
app.include_router(crawler.router, prefix=config.settings.api_prefix, tags=["Crawler Management"])
app.include_router(report.router, prefix=config.settings.api_prefix, tags=["Report Management"])
app.include_router(dashboard.router, prefix=config.settings.api_prefix, tags=["Data Dashboard"])
app.include_router(analysis.router, prefix=config.settings.api_prefix, tags=["AI Analysis"])
app.include_router(chat.router, prefix=config.settings.api_prefix, tags=["Chat"])
app.include_router(packaging.router, prefix=config.settings.api_prefix, tags=["Packaging"])


@app.get("/health", tags=["Health"])
async def health() -> dict[str, str]:
    """Lightweight health endpoint for uptime checks."""

    return {"status": "ok", "app": config.settings.app_name}
