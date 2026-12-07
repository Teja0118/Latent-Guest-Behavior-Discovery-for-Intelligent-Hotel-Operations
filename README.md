# Latent Guest Behavior Discovery for Intelligent Hotel Operations

A web application for classifying hotel guest behavior, generating service recommendations, and reviewing operational and guest analytics.

## Features

- Guest behavior prediction with recommendations and operational insights
- AI-generated behavioral analysis and executive summaries using Groq
- Analytics dashboards and prediction history
- Search, pagination, and CSV history export
- Authentication with role-based access

## Roles and data access

| Role | Access |
| --- | --- |
| Super Admin | All users' analytics and history; can create, change, and delete admin accounts and manage hotel users. The designated Super Admin account is protected from deletion. |
| Admin | All users' analytics and history; can manage and delete hotel users. Only the Super Admin can create, promote, demote, or delete admins. |
| Hotel User | Predictions and analytics based on their own history. |

At startup, the schema setup promotes the existing `simba@gmail.com` account to Super Admin. No manual role update is needed if that account already exists in the database.

## Requirements

- Python 3.11 or newer
- PostgreSQL database
- Groq API key

## Setup on Windows

Run these commands from the repository root in PowerShell. If `.env` already exists, keep it and skip the copy command:

```powershell
Copy-Item .env.example .env
cd app
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Edit the `.env` file in the repository root and provide the database connection values and Groq API key:

```dotenv
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_USER=your_postgres_user
POSTGRES_PASSWORD=your_postgres_password
POSTGRES_DB=hotel_guest_behavior
GROQ_API_KEY=your_groq_api_key
```

Create the PostgreSQL database before starting the application. The application creates its tables and applies the role/schema setup at startup. Keep `.env` private and do not commit it.

## Run the application

From the `app` directory, with the virtual environment active:

```powershell
uvicorn main:app --reload
```

Open the application at <http://127.0.0.1:8000>. FastAPI's interactive API documentation is available at <http://127.0.0.1:8000/docs>.

To stop the development server, press `Ctrl+C` in the terminal.

## Project structure

```text
app/
├── api/                 Routes, schemas, and application services
├── association_rules/   Association analysis
├── clustering/          Clustering workflows
├── data/                Source and processed datasets
├── database/            SQLAlchemy models and schema setup
├── models/              Saved model artifacts
├── preprocessing/       Data preparation utilities
├── recommendations/     Guest recommendations and operational insights
├── static/              CSS, JavaScript, and favicon
├── templates/           HTML pages
├── main.py              FastAPI application entry point
└── requirements.txt     Python dependencies
```

## Main API routes

| Method | Route | Purpose |
| --- | --- | --- |
| `POST` | `/register` | Register an account |
| `POST` | `/login` | Sign in and receive an access token |
| `POST` | `/predict-cluster` | Predict a guest segment |
| `GET` | `/analytics/summary` | Prediction totals and top segment |
| `GET` | `/analytics/cluster-distribution` | Segment distribution |
| `GET` | `/analytics/recent-predictions` | Recent predictions |
| `GET` | `/analytics/cluster-insights` | Segment insights |
| `GET` | `/analytics/operational-kpis` | Operational demand indicators |
| `GET` | `/analytics/segment-popularity` | Segment popularity |
| `GET` | `/analytics/ai-summary` | AI executive summary |
| `GET` | `/history/all` | Prediction history |
| `GET` | `/history/summary` | History totals and latest prediction |
| `GET` | `/history/export-csv` | Download history as CSV |

Protected routes require the bearer token returned by `/login`.
