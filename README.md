# Enterprise Data Platform Skeleton

This repository provides a FastAPI-based skeleton covering the enterprise features requested:

- User Center (RBAC, MFA, OAuth2/SSO hooks)
- Menu Management with AI-driven ordering recommendations
- Crawler Management with scheduling, monitoring, and optimization stubs
- Report Management with AI summaries and quality scoring placeholders
- Data Dashboard with widget recommendations
- AI Data Analysis endpoints for natural-language questions and anomaly detection
- Chat module with AI action hooks
- Packaging endpoints describing deployment automation

## Getting started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the API server:
   ```bash
   uvicorn app.main:app --reload
   ```
3. Explore the interactive docs at `http://localhost:8000/docs`.

## Notes

- The implementation uses in-memory stores for simplicity. Replace with database integrations and AI services for production.
- Feature flags in `app/config.py` allow toggling AI-powered behaviors.
