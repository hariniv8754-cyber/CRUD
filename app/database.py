
import sqlite3
import os
from pathlib import Path
from typing import Generator


DATABASE_PATH = os.getenv("DATABASE_PATH", "notes.db")


def get_connection() -> sqlite3.Connection:
    """Create a connection to the SQLite database."""

    db_path = DATABASE_PATH

    if db_path != ":memory:":
        Path(db_path).parent.mkdir(
            parents=True,
            exist_ok=True
        )

    connection = sqlite3.connect(
        db_path,
        timeout=10
    )

    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def init_db():
    """Create database tables if they do not exist."""

    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                content TEXT NOT NULL
            )
        """)

        connection.commit()

    finally:
        connection.close()


def get_db() -> Generator[sqlite3.Connection, None, None]:
    """Provide one database connection per request."""

    connection = get_connection()

    try:
        yield connection

    finally:
        connection.close()
