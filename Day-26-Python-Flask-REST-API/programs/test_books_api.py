import pytest
import books_api

INITIAL = [
    {"id": 1, "title": "Python Crash Course", "author": "Eric Matthes"},
    {"id": 2, "title": "Clean Code", "author": "Robert C. Martin"},
]


@pytest.fixture
def client():
    books_api.books[:] = [dict(b) for b in INITIAL]   # list ko in-place reset
    books_api.next_id = 3
    books_api.app.config["TESTING"] = True
    return books_api.app.test_client()


def test_list_books(client):
    response = client.get("/api/books")
    assert response.status_code == 200
    assert len(response.get_json()) == 2


def test_get_book_not_found(client):
    response = client.get("/api/books/99")
    assert response.status_code == 404
    assert response.get_json() == {"error": "Resource not found"}


def test_create_book(client):
    response = client.post(
        "/api/books", json={"title": "Fluent Python", "author": "Luciano Ramalho"}
    )
    assert response.status_code == 201
    assert response.get_json()["id"] == 3
    assert len(client.get("/api/books").get_json()) == 3


def test_create_book_missing_field(client):
    response = client.post("/api/books", json={"title": "No author"})
    assert response.status_code == 400


def test_update_book_partial(client):
    response = client.put("/api/books/1", json={"title": "Python Crash Course 3e"})
    assert response.status_code == 200
    assert response.get_json()["title"] == "Python Crash Course 3e"
    assert response.get_json()["author"] == "Eric Matthes"


def test_delete_book(client):
    assert client.delete("/api/books/1").status_code == 204
    assert client.get("/api/books/1").status_code == 404