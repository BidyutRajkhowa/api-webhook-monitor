from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from typing import Dict, Any
import sqlite3
import json
from datetime import datetime

app = FastAPI(title="API Webhook Monitor")

def init_db():
    conn = sqlite3.connect("webhooks.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS webhooks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            payload TEXT NOT NULL,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.post("/webhook")
async def receive_webhook(payload: Dict[str, Any]):
    conn = sqlite3.connect("webhooks.db")
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO webhooks (payload, created_at) VALUES (?, ?)", 
        (json.dumps(payload), timestamp)
    )
    conn.commit()
    webhook_id = cursor.lastrowid
    conn.close()
    return {"message": "Webhook saved!", "id": webhook_id, "created_at": timestamp}

@app.get("/webhooks")
def get_all_webhooks():
    conn = sqlite3.connect("webhooks.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, payload, created_at FROM webhooks ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return {"webhooks": [{"id": r[0], "payload": json.loads(r[1]), "created_at": r[2]} for r in rows]}

# Visual HTML Dashboard Endpoint
@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():
    conn = sqlite3.connect("webhooks.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, payload, created_at FROM webhooks ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()

    cards_html = ""
    for row in rows:
        formatted_json = json.dumps(json.loads(row[1]), indent=2)
        cards_html += f"""
        <div style="background:#1e1e1e; border:1px solid #333; border-radius:8px; padding:15px; margin-bottom:15px;">
            <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid #333; padding-bottom:8px; margin-bottom:10px;">
                <span style="color:#007acc; font-weight:bold; margin-right:15px;">ID: #{row[0]}</span>
                <span style="color:#888; font-size:0.85em;">{row[2] or 'N/A'}</span>
            </div>
            <pre style="color:#ce9178; margin:0; font-family:monospace; overflow-x:auto;">{formatted_json}</pre>
        </div>
        """

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Webhook Dashboard</title>
        <meta http-equiv="refresh" content="5">
        <style>
            body {{ font-family: system-ui, sans-serif; background: #121212; color: #e0e0e0; padding: 20px; max-width: 800px; margin: 0 auto; }}
            h1 {{ border-bottom: 2px solid #007acc; padding-bottom: 10px; }}
        </style>
    </head>
    <body>
        <h1>Webhook Activity Dashboard</h1>
        <p style="color:#888;">Auto-refreshing every 5 seconds...</p>
        <div>{cards_html if cards_html else '<p>No webhooks received yet.</p>'}</div>
    </body>
    </html>
    """