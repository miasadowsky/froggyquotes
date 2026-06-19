from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from typing import Optional
from .config import settings
from . import data
import sqlite3
from pydantic import BaseModel

DB_FILE = "froggyquotes.db"

"""
FastAPI application exposing a mock API:
- GET /health       -> quick status check
- GET /filters      -> list of filters
- GET /quotes       -> list of quotes
- GET /quotes/{id}  -> single quote by ID
- GET /frogs        -> list of frogs
- GET /frogs/{id}   -> single frog by ID

Future endpoints:
- POST /quotes      -> add single quote
- POST /frogs       -> add single frog

Notes:
- This is a DEVELOPMENT SHELL, not the final API.
- There is NO persistence (no DB); data resets on server restart.
- When your teammate's real API is ready, you can:
    A) change the frontend's API_BASE_URL to point at the real API, or
    B) turn this app into a proxy that forwards requests to the real API.
"""

app = FastAPI(title="Froggyquotes", version="0.1.0")

# Enable CORS (Cross-Origin Resource Sharing) for development:
# - This allows opening frontend/index.html directly from file://
# - and lets the browser call http://127.0.0.1:8100 without being blocked.
# IMPORTANT: In production it should be restrict allow_origins to known hosts
# http://127.0.0.1:8100/docs for API Docu

# Enable CORS so frontend (even from file://) can call API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    # DEV ONLY: allow all origins for simplicity
    allow_credentials=True,
    allow_methods=["*"],    # all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],    # allow any custom headers
)

# Model for receiving humidity data (POST request)
class HumidityData(BaseModel):
    value: int

# Serve frontend files (HTML, images, etc.)
app.mount("/static", StaticFiles(directory="frontend", html=True), name="static")

#ENDPOINTS
@app.get("/health")
def health():
    """
    Lightweight health check endpoint.
    Returns a minimal JSON indicating the server is alive
    and that this is the mock implementation.
    """
    return {"status": "ok", "mock": True}


@app.get("/filters")
def list_filters():
    con = sqlite3.connect(DB_FILE)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    cur.execute("SELECT * FROM filters")
    rows = cur.fetchall()

    con.close()

    return [dict(row) for row in rows]


@app.get("/quotes")
def list_quotes():
    con = sqlite3.connect(DB_FILE)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    cur.execute("SELECT * FROM quotes")
    rows = cur.fetchall()

    con.close()

    return [dict(row) for row in rows]


@app.get("/quotes/{quote_id}")
def get_quote(quote_id: int):
    con = sqlite3.connect(DB_FILE)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    cur.execute("SELECT * FROM quotes WHERE quoteid = ?", (quote_id,))
    row = cur.fetchone()

    con.close()

    if row:
        return dict(row)

    raise HTTPException(status_code=404, detail="Quote not found")


@app.get("/frogs")
def list_frogs():
    con = sqlite3.connect(DB_FILE)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    cur.execute("SELECT * FROM frogs")
    rows = cur.fetchall()

    con.close()

    return [dict(row) for row in rows]


@app.get("/frogs/{frog_id}")
def get_frog(frog_id: int):
    con = sqlite3.connect(DB_FILE)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    cur.execute("SELECT * FROM frogs WHERE frogid = ?", (frog_id,))
    row = cur.fetchone()

    con.close()

    if row:
        return dict(row)

    raise HTTPException(status_code=404, detail="Frog not found")


@app.get("/generate")
def generate_card(filter: str = Query(None)):
    con = sqlite3.connect(DB_FILE)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    # 1. RANDOM FROG
    cur.execute("SELECT * FROM frogs ORDER BY RANDOM() LIMIT 1")
    frog = cur.fetchone()

    if not frog:
        con.close()
        raise HTTPException(status_code=404, detail="No frogs found")

    frog = dict(frog)

    # 2. LEGENDARY CHECK
    if (
        "Mittwoch" in frog["name_de"] or
        "Morona" in frog["name_de"]
    ):
        if "Mittwoch" in frog["name_de"]:
            quote_text = "Es ist Mittwoch meine Kerle!  ( ͡° ͜ʖ ͡°)"
        elif "Morona" in frog["name_de"]:
            quote_text = "A legendary frog has revealed itself… _(:3 」∠)_"
        else:
            quote_text = "A legendary frog appears!"

        con.close()
        return {
            "frog": frog,
            "quote": quote_text
        }

    # 3. OPTIONAL FILTER
    if filter:
        cur.execute(
            "SELECT filterid FROM filters WHERE LOWER(filter)=LOWER(?)",
            (filter,)
        )
        filter_row = cur.fetchone()

        if filter_row:
            filter_id = filter_row["filterid"]

            cur.execute("""
                SELECT quote FROM quotes
                WHERE filterid = ?
                ORDER BY RANDOM()
                LIMIT 1
            """, (filter_id,))
        else:
            cur.execute("""
                SELECT quote FROM quotes
                ORDER BY RANDOM()
                LIMIT 1
            """)
    else:
        cur.execute("""
            SELECT quote FROM quotes
            ORDER BY RANDOM()
            LIMIT 1
        """)

    quote_row = cur.fetchone()

    if not quote_row:
        con.close()
        raise HTTPException(status_code=404, detail="No quotes found")

    con.close()

    return {
        "frog": frog,
        "quote": quote_row["quote"]
    }

# Endpoint to receive humidity value (currently not implemented)
@app.post("/humidity")
def receive_humidity(data: HumidityData):

    #RAW → %
    percent = 100 - int((data.value / 4095) * 100)

    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()

    cur.execute("""
        INSERT INTO humidity_data (value)
        VALUES (?)
    """, (percent,))

    con.commit()
    con.close()

    return {"status": "ok", "humidity": percent}

# Endpoint to return latest humidity value (currently not implemented)
@app.get("/humidity/latest")
def get_latest_humidity():

    con = sqlite3.connect(DB_FILE)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    cur.execute("""
        SELECT value FROM humidity_data
        ORDER BY id DESC
        LIMIT 1
    """)

    row = cur.fetchone()
    con.close()

    if row:
        return {"humidity": row["value"]}

    return {"humidity": 0}

# Run with:
#   uvicorn backend.api:app --reload --port 8100