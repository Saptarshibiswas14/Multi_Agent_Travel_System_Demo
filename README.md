# AI Travel Booking System

This repository contains a Streamlit-based multi-agent AI travel planner built with LangGraph, Groq LLMs, PostgreSQL checkpointing, and a Streamlit frontend.

## What is included

- `langgraph_env3/frontend.py` — Streamlit app UI
- `langgraph_env3/main.py` — LangGraph agent pipeline and app definition
- `main.py` — CLI launcher / shared app import path
- `requirements.txt` — Python dependencies for the project

## GitHub setup

1. Initialize git in the project root:
   ```powershell
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   ```
2. Create a GitHub repository on github.com.
3. Add your remote and push:
   ```powershell
   git remote add origin https://github.com/<your-username>/<your-repo>.git
   git push -u origin main
   ```

## Deploying the Streamlit app

GitHub itself stores the repository, but it does not directly host Python apps. To run the Streamlit app from this repository, use one of these options:

### Option 1: Streamlit Community Cloud

1. Push this repo to GitHub.
2. Go to https://share.streamlit.io and connect your GitHub account.
3. Choose your repository and set the main file to `langgraph_env3/frontend.py`.
4. Use Python 3.13 and install from `requirements.txt`.

### Option 2: Other host providers

You can also deploy with providers such as:
- Render
- Railway
- Fly.io
- Heroku

These services can deploy from your GitHub repository using a `requirements.txt` file and an app command like:

```bash
streamlit run langgraph_env3/frontend.py --server.port $PORT
```

## Local development

Activate the virtual environment and run:

```powershell
& .\langgraph_env3\Scripts\Activate.ps1
streamlit run langgraph_env3/frontend.py --server.port 8501
```

## Notes

- Do not commit the installed virtual environment.
- Keep any `.env` values or secrets out of GitHub.
