URL Shortener (Flask + SQLite)

Features:
- Shorten long URLs with random or custom code
- Redirect via /<short-code>
- SQLite storage
- Click tracking and optional expiry
- QR code per short link
- Bootstrap UI
- Ready for Docker and Render

Quick Start (Local):
1) git init (or clone your repo) and cd into folder
2) python -m venv .venv && source .venv/bin/activate   (Windows: .venv\Scripts\activate)
3) pip install -r requirements.txt
4) python app.py
App runs at http://127.0.0.1:8000

Docker (One Command):
1) docker compose up --build
App runs at http://127.0.0.1:8000

Deploy on Render:
- Push to a public GitHub repo
- New -> Web Service -> connect repo
- Start Command: gunicorn app:app --bind 0.0.0.0:$PORT
- (Optional) Set SECRET_KEY env var

Screen Recording Tips (1–2 mins):
- Create a short URL
- Open the short URL in new tab (redirect works)
- Show clicks increment on details page
- Show QR code
- Show GitHub repo and (if deployed) the public URL
