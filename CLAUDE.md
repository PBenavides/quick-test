# Quick Test — Hello World App

## Project Overview
A minimal full-stack hello world application for testing the AI Builder harness and Entire integration.

## Tech Stack
- **Frontend**: HTML + vanilla JavaScript (no framework, no build step)
- **Backend**: Python FastAPI (port 8000)
- **Database**: None (stateless)

## Project Structure
```
quick-test/
├── backend/
│   ├── main.py          # FastAPI app
│   └── requirements.txt # Python deps
├── frontend/
│   └── index.html       # Single-page frontend
├── docs/
│   └── REQS.md          # Requirements
├── .ai_builder/         # AI Builder harness (do not modify)
├── .entire/             # Entire CLI config
└── CLAUDE.md            # This file
```

## How to Run

**Backend:**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
python -m http.server 3000
# Open http://localhost:3000
```

## API Response Format
```json
{
  "message": "Hello, World!",
  "timestamp": "2026-04-25T20:00:00Z"
}
```

## Coding Patterns
- Keep it minimal — this is a test project
- No authentication, no database
- CORS enabled for localhost:3000
- Frontend fetches from http://localhost:8000
