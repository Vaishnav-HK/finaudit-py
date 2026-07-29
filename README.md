# FinAudit-Py 🏦

## 🌟 What is FinAudit-Py?

**FinAudit-Py** is an automated portfolio audit and risk microservice written in Python. It acts as an intelligent watchdog for investment portfolios, continuously analyzing transactions to ensure they comply with predefined risk and regulatory thresholds. 

### 🎯 The Problem it Solves
In modern financial institutions, monitoring thousands of trading portfolios for risk compliance (like over-concentration in a single asset or excessively large trades) is a manual, error-prone, and time-consuming process. Traditional systems often generate raw data alerts that require analysts to spend hours investigating and drafting compliance reports for management.

### 💡 Why is it Useful?
FinAudit-Py solves this by automating both the **detection** and the **reporting**:
1. **Automated Risk Engine:** Instantly evaluates portfolios against compliance rules (e.g., flagging transactions > $100,000 or single-asset concentrations > 30%).
2. **Generative AI Reporting:** Integrates directly with **Google Gemini GenAI** to automatically write human-readable, executive-ready compliance summaries and recommended corrective actions.
3. **API-First Design:** Built on FastAPI, it can be seamlessly plugged into any existing financial tech stack.

---

## 🛠️ Core Technology Stack
- **Language:** Python 3.13
- **Framework:** FastAPI
- **Database ORM:** SQLAlchemy (PostgreSQL via `psycopg`, SQLite fallback)
- **AI Integration:** Google Gemini API (via OpenAI-compatible SDK)
- **DevOps:** Docker, Docker Compose, GitHub Actions (CI/CD)
- **Testing:** PyTest (TDD)

---

## 🚀 Step-by-Step Setup Guide

You can run this project either natively on your machine or inside a Docker container. **Docker is highly recommended** as it spins up both the API and a PostgreSQL database automatically.

### Prerequisites
- Docker & Docker Compose installed (or Python 3.13 for bare-metal)
- A Google Gemini API Key. (Get one [here](https://aistudio.google.com/app/apikey))

### 1. Configure your Environment
1. Clone the repository and navigate into the project folder.
2. Create a `.env` file in the root directory by copying the example:
   ```bash
   cp .env.example .env
   ```
3. Open the `.env` file and paste your Gemini API Key:
   ```env
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   ```

### 2. Run the Application

#### Option A: Using Docker (Recommended)
This will start both the FastAPI server and a PostgreSQL database.
```bash
docker compose up --build
```
*Note: The web server will wait automatically until the database is ready.*

#### Option B: Running Locally (Bare Metal)
If you prefer running without Docker (uses a local SQLite DB for testing):
```bash
python -m venv venv
# Windows: .\venv\Scripts\Activate.ps1
# Mac/Linux: source venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```

---

## 💻 How to Use FinAudit-Py

Once the server is running (usually at `http://localhost:8000`), you can interact with it via the auto-generated Swagger UI or Postman.

### Using the Interactive Swagger UI
1. Open your browser and go to **[http://localhost:8000/docs](http://localhost:8000/docs)**
2. **Create a Portfolio:** Scroll to `POST /api/v1/portfolios/`, click **Try it out**, enter a client name like "John Doe", and hit **Execute**. (Note the ID returned, e.g., `1`).
3. **Add Transactions:** Go to `POST /api/v1/portfolios/{id}/transactions/`. Use the portfolio ID you just created, and add transactions (e.g., `"transaction_type": "buy"`, `"asset_symbol": "AAPL"`, `"amount": 150000.0`).
4. **Run the Audit:** Go to `POST /api/v1/portfolios/{id}/audit/` and hit **Execute**. The engine will evaluate the risk, call the Gemini AI, and return a beautiful, AI-generated executive summary of the violations directly in the API response!
5. **View History:** Use `GET /api/v1/portfolios/{id}/history/` to see past audits for a given portfolio.

### Using Postman
We have included a pre-configured Postman collection to make testing even easier!
1. Open Postman.
2. Import the `finaudit_postman_collection.json` file found in the root directory.
3. Use the pre-built requests to test the workflow instantly.

---

## 🧪 Running Tests
To ensure everything is working correctly, run the full PyTest suite:
```bash
pytest
```
