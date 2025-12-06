"""Dashboard endpoints for real-time visualization preferences."""
from __future__ import annotations

from typing import List

from fastapi import APIRouter

from app import config
from app.schemas.dashboard import DashboardRecommendation, DashboardView, Widget

router = APIRouter()

WIDGETS: List[Widget] = [
    Widget(id=1, title="Sales Trend", chart_type="line", datasource="sales", permissions=["view:dashboard"]),
    Widget(id=2, title="Crawl Volume", chart_type="bar", datasource="crawlers", permissions=["view:dashboard"]),
]
VIEWS: List[DashboardView] = [DashboardView(id=1, name="Default", widgets=WIDGETS)]


@router.get("/dashboards", response_model=List[DashboardView])
async def list_dashboards(role: str | None = None) -> List[DashboardView]:
    """List dashboards filtered by role permissions."""

    if not role:
        return VIEWS
    filtered_widgets = [widget for widget in WIDGETS if role in widget.permissions]
    return [DashboardView(id=view.id, name=view.name, widgets=filtered_widgets) for view in VIEWS]


@router.get("/dashboards/ai/recommendations", response_model=DashboardRecommendation)
async def recommend_widgets(user: str | None = None) -> DashboardRecommendation:
    """Recommend widgets and forecasts using AI hints."""

    if not config.settings.enable_ai_dashboard_recommendations:
        return DashboardRecommendation(widgets=[], forecast="AI recommendations disabled")
    ids = [widget.id for widget in WIDGETS]
    forecast = "Predicted upward trend in conversions over next 7 days"
    if user:
        forecast += f" for {user}"
    return DashboardRecommendation(widgets=ids, forecast=forecast)
