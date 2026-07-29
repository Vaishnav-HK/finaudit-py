# FinAudit-Py

## Overview
**FinAudit-Py** is an enterprise-grade automated portfolio audit and risk microservice written in Python. Designed with Fidelity's rigorous standards in mind, this service automates compliance checks on trading portfolios by identifying high-concentration assets and large volume transaction anomalies. It uses **Google Gemini GenAI** to generate executive-ready compliance summaries.

## Core Technology Stack
- **Language:** Python 3.13
- **Framework:** FastAPI
- **Database ORM:** SQLAlchemy (with `psycopg` driver for PostgreSQL, falling back to SQLite for local tests)
- **AI Integration:** Google Gemini API via OpenAI-compatible endpoints
- **Testing:** PyTest (TDD, mocking out AI dependencies)
- **DevOps:** Docker, Docker Compose, GitHub Actions (CI/CD)

## Architecture Diagram & Structure

```
finaudit-py/
├── .github/workflows/ci-cd.yml   # CI/CD Pipeline config
├── app/
│   ├── api/v1/                   # REST API layer (endpoints & routing)
│   ├── core/                     # Configuration and DB session setups
│   ├── models/                   # SQLAlchemy ORM SQL schemas
│   ├── schemas/                  # Pydantic validation request/response models
│   ├── services/                 # Business logic: RiskEvaluator & ComplianceSummarizer
│   └── main.py                   # FastAPI Application Entrypoint
├── tests/                        # Full PyTest suite
├── Dockerfile                    # Multi-stage optimized Docker build
├── docker-compose.yml            # Postgres DB + Web Orchestration
└── finaudit_postman_collection.json
```

## Running Locally (Bare Metal)

1. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your environment keys in `.env` (copy from `.env.example`):
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```
4. Run the server:
   ```bash
   uvicorn app.main:app --reload
   ```
5. Access Swagger UI docs at `http://localhost:8000/docs`.

## Running with Docker (Production Ready)

To launch the multi-container environment with PostgreSQL:
```bash
# Make sure to provide the Gemini API key through the environment
export GEMINI_API_KEY=your_gemini_api_key_here
docker compose up --build
```
*Note: The web server waits via healthchecks until the PostgreSQL database is fully ready.*

## API Endpoints

- **`POST /api/v1/portfolios/`**: Create a new portfolio profile.
- **`POST /api/v1/portfolios/{id}/transactions/`**: Push transaction data to a portfolio.
- **`POST /api/v1/portfolios/{id}/audit/`**: Trigger the Risk Engine, evaluate compliance rules, and generate an AI-powered summary via Gemini.
- **`GET /api/v1/portfolios/{id}/history/`**: Fetch all historical audit results.

*You can test these easily using the provided `finaudit_postman_collection.json` inside Postman.*

## Testing
Run the PyTest test suite (defaults safely to in-memory SQLite):
```bash
pytest
```
