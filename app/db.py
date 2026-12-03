"""SQLite persistence for ParcelPilot.

Uses the standard library ``sqlite3`` module so the demo has zero infrastructure.
"""

import os
import sqlite3
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta

DEFAULT_DB_PATH = "parcelpilot.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS parcels (
    tracking_id      TEXT PRIMARY KEY,
    recipient_name   TEXT NOT NULL,
    destination_city TEXT NOT NULL,
    postcode         TEXT NOT NULL,
    service          TEXT NOT NULL CHECK (service IN ('standard', 'express')),
    weight_kg        REAL NOT NULL,
    status           TEXT NOT NULL,
    created_at       TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS tracking_events (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    tracking_id TEXT NOT NULL REFERENCES parcels (tracking_id),
    occurred_at TEXT NOT NULL,
    status      TEXT NOT NULL,
    location    TEXT NOT NULL,
    description TEXT NOT NULL
);
"""


def db_path() -> str:
    return os.environ.get("PARCELPILOT_DB", DEFAULT_DB_PATH)


def connect(path: str | None = None) -> sqlite3.Connection:
    conn = sqlite3.connect(path or db_path(), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def get_db() -> Iterator[sqlite3.Connection]:
    """FastAPI dependency that yields a connection per request."""
    conn = connect()
    try:
        yield conn
    finally:
        conn.close()


def init_db(conn: sqlite3.Connection, seed: bool = True) -> None:
    conn.executescript(SCHEMA)
    if seed and conn.execute("SELECT COUNT(*) FROM parcels").fetchone()[0] == 0:
        _seed(conn)
    conn.commit()


def _seed(conn: sqlite3.Connection) -> None:
    now = datetime.now(UTC).replace(microsecond=0)

    def ts(hours_ago: int) -> str:
        return (now - timedelta(hours=hours_ago)).isoformat()

    parcels = [
        (
            "DF100000001NL",
            "Sanne de Vries",
            "Amsterdam",
            "1012 AB",
            "standard",
            1.2,
            "delivered",
            ts(52),
        ),
        (
            "DF100000002NL",
            "Daan Jansen",
            "Rotterdam",
            "3011 AD",
            "express",
            0.4,
            "out_for_delivery",
            ts(20),
        ),
        (
            "DF100000003NL",
            "Emma Bakker",
            "Utrecht",
            "3511 AX",
            "standard",
            3.8,
            "in_transit",
            ts(10),
        ),
        (
            "DF100000004NL",
            "Lucas Visser",
            "Eindhoven",
            "5611 EM",
            "standard",
            12.5,
            "exception",
            ts(30),
        ),
        (
            "DF100000005NL",
            "Julia Smit",
            "Groningen",
            "9711 LM",
            "express",
            0.9,
            "registered",
            ts(1),
        ),
    ]
    conn.executemany("INSERT INTO parcels VALUES (?, ?, ?, ?, ?, ?, ?, ?)", parcels)

    events = [
        ("DF100000001NL", ts(52), "registered", "Webshop", "Shipment announced by sender"),
        ("DF100000001NL", ts(40), "in_transit", "Hub Nieuwegein", "Sorted at hub"),
        ("DF100000001NL", ts(28), "out_for_delivery", "Depot Amsterdam", "Out for delivery"),
        ("DF100000001NL", ts(26), "delivered", "Amsterdam", "Delivered to recipient"),
        ("DF100000002NL", ts(20), "registered", "Webshop", "Shipment announced by sender"),
        ("DF100000002NL", ts(12), "in_transit", "Hub Nieuwegein", "Sorted at hub"),
        ("DF100000002NL", ts(2), "out_for_delivery", "Depot Rotterdam", "Out for delivery"),
        ("DF100000003NL", ts(10), "registered", "Webshop", "Shipment announced by sender"),
        ("DF100000003NL", ts(4), "in_transit", "Hub Nieuwegein", "Sorted at hub"),
        ("DF100000004NL", ts(30), "registered", "Webshop", "Shipment announced by sender"),
        ("DF100000004NL", ts(22), "in_transit", "Hub Den Bosch", "Sorted at hub"),
        ("DF100000004NL", ts(6), "exception", "Depot Eindhoven", "Address incomplete"),
        ("DF100000005NL", ts(1), "registered", "Webshop", "Shipment announced by sender"),
    ]
    conn.executemany(
        "INSERT INTO tracking_events (tracking_id, occurred_at, status, location, description) "
        "VALUES (?, ?, ?, ?, ?)",
        events,
    )
