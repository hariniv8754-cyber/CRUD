# Notes and Chat CRUD API

A beginner-friendly REST API built using FastAPI and SQLite.

This project demonstrates database operations, CRUD endpoints, request validation, parameterized SQL queries, dependency injection, logging, and API testing.

## Features

- Create, read, update, and delete notes
- Store chat messages in SQLite
- Get notes by ID
- Validate API request data using Pydantic
- Use parameterized SQL queries
- Use a database connection per request with `Depends()`
- Handle 404 and validation errors
- Log important application events
- Test API endpoints using pytest and TestClient

## Technologies Used

- Python
- FastAPI
- SQLite
- Pydantic
- pytest
- HTTPX

## Project Structure

```text
fastapi_notes_api/
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── schemas.py
│   └── main.py
│
├── tests/
│   └── test_api.py
│
├── requirements.txt
├── pytest.ini
├── .gitignore
└── notes.db
```

## Installation

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn app.main:app --reload
```

Open the following URL in your browser:

http://127.0.0.1:8000

## Swagger API Documentation

FastAPI automatically generates interactive API documentation.

Open:

http://127.0.0.1:8000/docs

You can test all endpoints directly from Swagger UI.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API status |
| POST | `/notes` | Create a note |
| GET | `/notes` | Get all notes |
| GET | `/notes/{note_id}` | Get note by ID |
| PUT | `/notes/{note_id}` | Update a note |
| DELETE | `/notes/{note_id}` | Delete a note |
| POST | `/messages` | Store a chat message |
| GET | `/messages` | Get chat messages |

## Example Request

### Create a note

POST `/notes`

```json
{
  "title": "Python",
  "content": "Learn FastAPI and SQLite"
}
```

Example response:

```json
{
  "id": 1,
  "title": "Python",
  "content": "Learn FastAPI and SQLite"
}
```

## Database

The application automatically creates a SQLite database named `notes.db`.

It contains two tables:

- `notes`
- `messages`

The database is initialized when the application starts.

## SQL Injection Prevention

The application uses parameterized SQL queries.

Example:

```python
db.execute(
    "SELECT * FROM notes WHERE id = ?",
    (note_id,)
)
```

This separates SQL commands from user input.

## ORM Overview

This project uses Python's `sqlite3` module to demonstrate direct SQL queries.

An ORM (Object Relational Mapper) allows developers to work with database records using Python classes instead of writing SQL manually.

Popular Python ORMs:

- SQLAlchemy
- SQLModel

Example ORM model using SQLAlchemy:

```python
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Note(Base):
    __tablename__ = "notes"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    title: Mapped[str]
    content: Mapped[str]
```

With an ORM, database operations can be written using Python objects.

## Run Tests

Run all tests:

```bash
pytest -v
```

The project includes 8 tests covering:

1. Health endpoint
2. Create and list notes
3. Get note by ID
4. Update note
5. Delete note
6. 404 error
7. Validation error
8. Chat message storage

## Learning Outcome

After completing this project, you will understand how to connect FastAPI with SQLite, perform CRUD operations, validate requests, handle database connections using dependencies, and test APIs using pytest.