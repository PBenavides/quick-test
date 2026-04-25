# Requirements: Hello World App

## Goal
Build a minimal full-stack app with a Python FastAPI backend and a vanilla HTML/JS frontend. The app displays a greeting message fetched from the API and lets the user type their name to get a personalized greeting.

## Features

### Feature 1: Greeting API
- `GET /api/hello` — returns `{"message": "Hello, World!", "timestamp": "<now>"}`
- `GET /api/hello?name=Pablo` — returns `{"message": "Hello, Pablo!", "timestamp": "<now>"}`
- CORS enabled for `http://localhost:3000`

### Feature 2: Frontend Page
- Single `index.html` with inline CSS and JS (no build step)
- Text input for the user's name
- "Greet Me" button
- Displays the greeting message from the API
- Clean, centered layout with a card-style UI
- Shows the timestamp from the response

### Feature 3: Health Check
- `GET /api/health` — returns `{"status": "ok"}`
- Frontend shows a green/red dot indicating backend connectivity (checks on page load)

## Non-Goals
- No database
- No authentication
- No framework (React, Vue, etc.) — vanilla HTML/JS only
- No Docker
