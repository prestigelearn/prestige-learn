# Prestige Learn — local prototype

A beginner-friendly Flask + Ollama learning assistant prototype.

## Requirements
- Windows 10/11
- Python 3.10+
- Ollama for Windows
- The `llama3.2:1b` model (or update `MODEL` in `app.py`)

## Setup

1. Install Python from https://www.python.org/downloads/
2. Install Ollama from https://ollama.com/download
3. Install VS Code from https://code.visualstudio.com/
4. Open PowerShell in this project folder.
5. Create a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

6. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

7. Download/run the model:

   ```powershell
   ollama run llama3.2:1b
   ```

   Keep Ollama running. You can close the model chat after it has downloaded.

8. In a second PowerShell terminal, start the website:

   ```powershell
   py app.py
   ```

9. Open http://127.0.0.1:5000 in your browser.

## Notes
- This prototype runs locally on your computer.
- Chat messages are held in browser memory for the current page session; they are not saved to a database.
- The app sends chat prompts to your local Ollama service.
- Do not expose Flask's development server or Ollama directly to the public internet.
- This is a prototype, not a production-ready service. Before public launch, add authentication, secure session handling, persistent storage, rate limits, privacy controls, moderation, monitoring, and production hosting.
