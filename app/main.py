import secrets
import sqlite3
from contextlib import asynccontextmanager
from datetime import UTC, datetime
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.db import connect, get_db, init_db
from app.models import EventCreate, Parcel, ParcelCreate, TrackingEvent

STATIC_DIR = Path(__file__).parent / "static"


@asynccontextmanager
async def lifespan(_: FastAPI):
    conn = connect()
    init_db(conn)
    conn.close()
    yield


app = FastAPI(
    title="ParcelPilot",
    description="Parcel tracking API for DutchFreight",
    version="0.1.0",
    lifespan=lifespan,
)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

Db = Annotated[sqlite3.Connection, Depends(get_db)]


def _load_parcel(db: sqlite3.Connection, tracking_id: str) -> Parcel:
    row = db.execute("SELECT * FROM parcels WHERE tracking_id = ?", (tracking_id,)).fetchone()
    if row is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Parcel {tracking_id} not found")
    events = db.execute(
        "SELECT occurred_at, status, location, description FROM tracking_events "
        "WHERE tracking_id = ? ORDER BY occurred_at",
        (row["tracking_id"],),
    ).fetchall()
    return Parcel(**dict(row), events=[TrackingEvent(**dict(e)) for e in events])


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/parcels")
def list_parcels(db: Db, limit: int = 50) -> list[Parcel]:
    rows = db.execute(
        "SELECT tracking_id FROM parcels ORDER BY created_at DESC LIMIT ?", (min(limit, 200),)
    ).fetchall()
    return [_load_parcel(db, r["tracking_id"]) for r in rows]


@app.get("/api/parcels/search")
def search_parcels(recipient: str) -> list[Parcel]:
    """Customer-service search: find parcels by (part of) the recipient's name."""
    conn = connect()
    try:
        rows = conn.execute(
            f"SELECT tracking_id FROM parcels WHERE recipient_name LIKE '%{recipient}%' "
            "ORDER BY created_at DESC LIMIT 20"
        ).fetchall()
        return [_load_parcel(conn, r["tracking_id"]) for r in rows]
    finally:
        conn.close()


@app.get("/api/parcels/{tracking_id}")
def get_parcel(tracking_id: str, db: Db) -> Parcel:
    return _load_parcel(db, tracking_id)


@app.post("/api/parcels", status_code=status.HTTP_201_CREATED)
def create_parcel(body: ParcelCreate, db: Db) -> Parcel:
    tracking_id = f"DF{secrets.randbelow(10**9):09d}NL"
    now = datetime.now(UTC).replace(microsecond=0).isoformat()
    db.execute(
        "INSERT INTO parcels VALUES (?, ?, ?, ?, ?, ?, 'registered', ?)",
        (
            tracking_id,
            body.recipient_name,
            body.destination_city,
            body.postcode,
            body.service,
            body.weight_kg,
            now,
        ),
    )
    db.execute(
        "INSERT INTO tracking_events (tracking_id, occurred_at, status, location, description) "
        "VALUES (?, ?, 'registered', 'Webshop', 'Shipment announced by sender')",
        (tracking_id, now),
    )
    db.commit()
    return _load_parcel(db, tracking_id)


@app.post("/api/parcels/{tracking_id}/events", status_code=status.HTTP_201_CREATED)
def add_event(tracking_id: str, body: EventCreate, db: Db) -> Parcel:
    parcel = _load_parcel(db, tracking_id)
    now = datetime.now(UTC).replace(microsecond=0).isoformat()
    db.execute(
        "INSERT INTO tracking_events (tracking_id, occurred_at, status, location, description) "
        "VALUES (?, ?, ?, ?, ?)",
        (parcel.tracking_id, now, body.status, body.location, body.description),
    )
    db.execute(
        "UPDATE parcels SET status = ? WHERE tracking_id = ?", (body.status, parcel.tracking_id)
    )
    db.commit()
    return _load_parcel(db, parcel.tracking_id)
