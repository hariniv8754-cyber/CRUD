
import logging
import sqlite3
from contextlib import asynccontextmanager

from fastapi import (
    FastAPI,
    Depends,
    HTTPException,
    status
)

from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlite3 import Connection

from app.database import init_db, get_db
from app.schemas import (
    NoteCreate,
    NoteUpdate,
    NoteResponse,
    MessageCreate,
    MessageResponse
)


# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# Initialize database when application starts
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    logger.info("Database initialized")
    yield
    logger.info("Application stopped")


app = FastAPI(
    title="Notes and Chat CRUD API",
    description="FastAPI CRUD API using SQLite",
    version="1.0.0",
    lifespan=lifespan
)


# Friendly validation error response
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    logger.warning("Validation error: %s", exc.errors())

    return JSONResponse(
        status_code=422,
        content={
            "message": "Invalid request data",
            "errors": exc.errors()
        }
    )


# Friendly database error response
@app.exception_handler(sqlite3.Error)
async def database_exception_handler(request, exc):
    logger.exception("Database error")

    return JSONResponse(
        status_code=500,
        content={
            "message": "A database error occurred. Please try again."
        }
    )


# Health check
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# -------------------------
# CREATE NOTE
# -------------------------
@app.post(
    "/notes",
    response_model=NoteResponse,
    status_code=status.HTTP_201_CREATED
)
def create_note(
    note: NoteCreate,
    db: Connection = Depends(get_db)
):
    cursor = db.execute(
        """
        INSERT INTO notes (title, content)
        VALUES (?, ?)
        """,
        (note.title, note.content)
    )

    db.commit()

    note_id = cursor.lastrowid

    logger.info("Note created with ID %s", note_id)

    return {
        "id": note_id,
        "title": note.title,
        "content": note.content
    }


# -------------------------
# GET ALL NOTES
# -------------------------
@app.get(
    "/notes",
    response_model=list[NoteResponse]
)
def get_notes(
    db: Connection = Depends(get_db)
):
    cursor = db.execute(
        "SELECT id, title, content FROM notes ORDER BY id"
    )

    notes = cursor.fetchall()

    return [dict(note) for note in notes]


# -------------------------
# GET NOTE BY ID
# -------------------------
@app.get(
    "/notes/{note_id}",
    response_model=NoteResponse
)
def get_note(
    note_id: int,
    db: Connection = Depends(get_db)
):
    cursor = db.execute(
        """
        SELECT id, title, content
        FROM notes
        WHERE id = ?
        """,
        (note_id,)
    )

    note = cursor.fetchone()

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return dict(note)


# -------------------------
# UPDATE NOTE
# -------------------------
@app.put(
    "/notes/{note_id}",
    response_model=NoteResponse
)
def update_note(
    note_id: int,
    note: NoteUpdate,
    db: Connection = Depends(get_db)
):
    cursor = db.execute(
        """
        UPDATE notes
        SET title = ?, content = ?
        WHERE id = ?
        """,
        (note.title, note.content, note_id)
    )

    db.commit()

    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    logger.info("Note updated with ID %s", note_id)

    return {
        "id": note_id,
        "title": note.title,
        "content": note.content
    }


# -------------------------
# DELETE NOTE
# -------------------------
@app.delete(
    "/notes/{note_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_note(
    note_id: int,
    db: Connection = Depends(get_db)
):
    cursor = db.execute(
        "DELETE FROM notes WHERE id = ?",
        (note_id,)
    )

    db.commit()

    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    logger.info("Note deleted with ID %s", note_id)

    return None


# -------------------------
# CREATE CHAT MESSAGE
# -------------------------
@app.post(
    "/messages",
    response_model=MessageResponse,
    status_code=status.HTTP_201_CREATED
)
def create_message(
    message: MessageCreate,
    db: Connection = Depends(get_db)
):
    cursor = db.execute(
        """
        INSERT INTO messages (role, content)
        VALUES (?, ?)
        """,
        (message.role, message.content)
    )

    db.commit()

    message_id = cursor.lastrowid

    logger.info("Message saved with ID %s", message_id)

    return {
        "id": message_id,
        "role": message.role,
        "content": message.content
    }


# -------------------------
# GET CHAT MESSAGES
# -------------------------
@app.get(
    "/messages",
    response_model=list[MessageResponse]
)
def get_messages(
    db: Connection = Depends(get_db)
):
    cursor = db.execute(
        """
        SELECT id, role, content
        FROM messages
        ORDER BY id
        """
    )

    messages = cursor.fetchall()

    return [dict(message) for message in messages]
