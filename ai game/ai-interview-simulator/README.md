# AI Interview Simulator

Lightweight AI-powered interview simulator with Flask backend and HTML/CSS/JS frontend.

Features:
- Multiple categories: Technical, HR, Aptitude, Coding
- Keyword-based answer evaluation
- Timer, feedback, adaptive difficulty
- Chat-style UI with light/dark themes

Quick start (local):

1. Create and activate a Python virtualenv

```bash
python -m venv venv
venv\Scripts\activate    # Windows
source venv/bin/activate # macOS / Linux
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app locally

```bash
python app.py
```

4. Open http://127.0.0.1:5000 in your browser

Production deployment: do not use Flask's built-in dev server in production. Use a WSGI server such as `gunicorn` with `gunicorn app:app` or deploy via the existing `Procfile`.

Deployment: The app is standard Flask; use Render/Railway/Replit by pointing to `app.py` and installing `requirements.txt`.

Notes:
- AI logic is intentionally lightweight and offline (keyword matching + heuristic scoring). Replace with OpenAI or stronger NLP models by editing `ai_engine/*` modules.
