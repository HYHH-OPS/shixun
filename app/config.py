"""Application configuration and static fixtures for the demo platform."""
from __future__ import annotations

from pydantic import BaseSettings


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables.

    The settings object centralizes commonly tuned values for the demo platform
    such as the API prefix and feature flags controlling AI augmentations.
    """

    app_name: str = "Enterprise Data Platform"
    api_prefix: str = "/api/v1"
    enable_ai_security: bool = True
    enable_ai_menu_optimizer: bool = True
    enable_ai_crawler_optimizer: bool = True
    enable_ai_reporting: bool = True
    enable_ai_dashboard_recommendations: bool = True
    enable_ai_conversational_agent: bool = True


settings = Settings()
