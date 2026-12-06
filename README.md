# Prestige Learn

**An AI-powered learning platform for high-school students.**

Prestige Learn is an educational technology project designed to make learning more accessible through AI-powered tutoring and personalized learning tools.

## Current Development

Prestige Learn is currently under active development. The initial prototype uses Python, Flask, and Ollama.

## Requirements

- Windows 10/11
- Python 3.10+
- Ollama for Windows
- The `llama3.2:1b` model (or update `MODEL` in `app.py`)

## Setup

1. Install Python from https://www.python.org/downloads/
2. Install Ollama from https://ollama.com/download
3. Install VS Code from https://code.visualstudio.com/
4. Open PowerShell in the project folder.
5. Create a virtual environment:

   ```powershell
   python -m venv .venv
   ```

6. Install dependencies:

   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

7. Download and run the AI model:

   ```powershell
   ollama run llama3.2:1b
   ```

8. In a second terminal, start the website:

   ```powershell
   python app.py
   ```

9. Open http://127.0.0.1:5000 in your browser.

## Project Notes

- The prototype currently runs locally.
- Chat messages are held in browser memory for the current page session.
- The application communicates with your local Ollama service.
- This is not yet a production-ready public service.

## Future Development

- AI-powered tutoring
- Personalized quizzes
- Flashcards
- Study planning
- Student progress tracking
- User accounts and dashboards

## Security

Never expose Flask's development server or Ollama directly to the public internet. Before public deployment, implement authentication, secure session handling, persistent storage, rate limits, privacy controls, moderation, monitoring, and production hosting.

---

**Built as an independent educational technology project.**