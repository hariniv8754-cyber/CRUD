
import pytest

from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Use a separate database for each test
    test_db = tmp_path / "test_notes.db"

    monkeypatch.setenv(
        "DATABASE_PATH",
        str(test_db)
    )

    with TestClient(app) as test_client:
        yield test_client


# 1. Test health endpoint
def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }


# 2. Test create note and get all notes
def test_create_and_list_notes(client):
    response = client.post(
        "/notes",
        json={
            "title": "Python",
            "content": "Learn FastAPI"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Python"
    assert data["content"] == "Learn FastAPI"

    list_response = client.get("/notes")

    assert list_response.status_code == 200
    assert len(list_response.json()) == 1


# 3. Test get note by ID
def test_get_note_by_id(client):
    create_response = client.post(
        "/notes",
        json={
            "title": "Database",
            "content": "Learn SQLite"
        }
    )

    note_id = create_response.json()["id"]

    response = client.get(
        f"/notes/{note_id}"
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Database"


# 4. Test update note
def test_update_note(client):
    create_response = client.post(
        "/notes",
        json={
            "title": "Old Title",
            "content": "Old Content"
        }
    )

    note_id = create_response.json()["id"]

    response = client.put(
        f"/notes/{note_id}",
        json={
            "title": "New Title",
            "content": "New Content"
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "New Title"
    assert response.json()["content"] == "New Content"


# 5. Test delete note
def test_delete_note(client):
    create_response = client.post(
        "/notes",
        json={
            "title": "Delete Me",
            "content": "Temporary note"
        }
    )

    note_id = create_response.json()["id"]

    response = client.delete(
        f"/notes/{note_id}"
    )

    assert response.status_code == 204

    get_response = client.get(
        f"/notes/{note_id}"
    )

    assert get_response.status_code == 404


# 6. Test 404 error
def test_note_not_found(client):
    response = client.get("/notes/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Note not found"


# 7. Test validation error
def test_validation_error(client):
    response = client.post(
        "/notes",
        json={
            "title": "",
            "content": "Some content"
        }
    )

    assert response.status_code == 422

    data = response.json()

    assert data["message"] == "Invalid request data"
    assert "errors" in data


# 8. Test chat messages
def test_chat_messages(client):
    response = client.post(
        "/messages",
        json={
            "role": "user",
            "content": "Hello bot"
        }
    )

    assert response.status_code == 201
    assert response.json()["content"] == "Hello bot"

    list_response = client.get("/messages")

    assert list_response.status_code == 200
    assert len(list_response.json()) == 1
    assert list_response.json()[0]["role"] == "user"
