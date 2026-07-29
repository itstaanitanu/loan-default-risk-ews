# Loan Default Risk Early Warning System

AI-assisted system to identify borrowers at risk of becoming delinquent within the next 30 days.

The system analyses repayment behaviour, transaction signals, and loan information to generate risk scores, alerts, recommended actions, and explainable insights for credit analysts.


## Features

- Rule-based borrower risk scoring
- Risk categorization:
  - Low
  - Watchlist
  - High Risk
  - Critical

- Early warning signals:
  - Payment delays
  - Failed auto-debits
  - High utilization
  - Missed payments

- Streamlit dashboard for monitoring borrowers
- AI Risk Analyst Assistant using LLM
- Explainable and auditable AI responses


## Architecture

Streamlit Dashboard
|
|
FastAPI Backend
|

| | |
Risk DB LLM
Engine



## Tech Stack

Backend:
- Python 3.11
- FastAPI
- SQLAlchemy
- SQLite

Frontend:
- Streamlit

AI:
- LLM API integration


# Getting Started

Follow these steps to run the project locally.


## Step 1: Clone Repository

git clone <repository-url>
cd loan-default-risk-ews

## Step 2: Create Virtual Environment

python3.11 -m venv virtual_env

## Step 3: Activate Environment

Mac/Linux - source virtual_env/bin/activate
Windows - virtual_env\Scripts\activate

## Step 4: Install Dependencies

pip install -r requirements.txt

## Step 5: Configure Environment Variables

Create your local `.env` file by copying the sample configuration: .env.example
Open the newly created .env file and update the the actual values
.env.example is only a template

## Step 6: Initialize Database

python -m app.db.seed

## Step 7: Run Backend

Terminal 1: python run.py
Backend: http://0.0.0:8000
API Docs: http://0.0.0:8000/docs

## Step 8: Run Streamlit Dashboard

Terminal 2:streamlit run app/streamlit_app/dashboard.py
Dashboard: http://localhost:8501

