# BI Analytics Copilot — Architecture

## 1. Project Overview

BI Analytics Copilot is an AI-powered Business Intelligence application
that allows business users to ask questions about their data in natural
language and receive evidence-based analytical insights.

Example question:

"Why did revenue decrease in November compared to October?"

## 2. Technology Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Backend API | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Data Analysis | Pandas, NumPy |
| Visualization | Plotly |
| LLM | Google Gemini |
| Agent Orchestration | LangGraph |
| SQL Validation | SQLGlot |
| Testing | Pytest, HTTPX |
| Deployment | Docker |

## 3. System Architecture

User
  |
  v
Streamlit Frontend
  |
  v
FastAPI Backend
  |
  v
LangGraph Agent Workflow
  |
  +--> Database Schema Inspection
  |
  +--> Natural Language to SQL
  |
  +--> SQL Validation (SQLGlot)
  |
  +--> Read-Only Query Execution
  |
  +--> Data Analysis (Pandas)
  |
  +--> Visualization (Plotly)
  |
  +--> Evidence-Based Insight Generation
  |
  v
Results returned to the user

## 4. Database Design

The initial retail analytics database will contain:

- customers
- products
- orders
- order_items

Relationships:

- One customer can place multiple orders.
- One order can contain multiple order items.
- One product can appear in multiple order items.
- Each order item references one product.

## 5. Security Principles

- Store credentials in environment variables.
- Never commit .env files or API keys.
- Use a dedicated read-only database role for AI-generated SQL.
- Validate generated SQL before execution.
- Reject destructive SQL operations.
- Apply query timeouts and result limits.
- Never expose database administrator credentials to the AI agent.

## 6. Development Roadmap

1. Configure PostgreSQL.
2. Design relational database schema.
3. Generate realistic sample retail data.
4. Integrate SQLAlchemy with FastAPI.
5. Implement database schema inspection.
6. Build natural-language-to-SQL workflow.
7. Implement SQL validation and safe execution.
8. Add analytical insights and visualizations.
9. Integrate LangGraph and Gemini.
10. Build Streamlit frontend.
11. Add automated tests.
12. Containerize and deploy using Docker.

## 7. Current Development Status

Completed:
- Initial repository structure.
- Python virtual environment and dependencies.
- Centralized application configuration.
- Initial FastAPI application.
- Root and health endpoints.

In progress:
- PostgreSQL authentication and database setup.
