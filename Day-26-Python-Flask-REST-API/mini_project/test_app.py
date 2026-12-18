import json
import pytest
import app as task_app

API_KEY = "test-key"
AUTH = {"X-API-Key": API_KEY}


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("API_KEY", API_KEY)
    task_app.app.config["TASK_FILE"] = str(tmp_path / "tasks.json")
    task_app.app.config["TESTING"] = True
    return task_app.app.test_client()


def add_task(client, title="Study GATE"):
    return client.post("/api/tasks", json={"title": title}, headers=AUTH)


def test_list_empty(client):
    response = client.get("/api/tasks")
    assert response.status_code == 200
    assert response.get_json() == []


def test_create_requires_api_key(client):
    no_key = client.post("/api/tasks", json={"title": "A"})
    wrong_key = client.post("/api/tasks", json={"title": "A"}, headers={"X-API-Key": "nope"})
    assert no_key.status_code == 401
    assert wrong_key.status_code == 401


def test_create_task(client):
    response = add_task(client)
    assert response.status_code == 201
    assert response.get_json() == {"id": 1, "title": "Study GATE", "done": False}


def test_create_blank_title(client):
    response = add_task(client, "   ")
    assert response.status_code == 400


def test_create_invalid_done(client):
    response = client.post(
        "/api/tasks", json={"title": "A", "done": "yes"}, headers=AUTH
    )
    assert response.status_code == 400


def test_get_task(client):
    add_task(client)
    response = client.get("/api/tasks/1")
    assert response.status_code == 200
    assert response.get_json()["title"] == "Study GATE"


def test_get_missing_task(client):
    response = client.get("/api/tasks/99")
    assert response.status_code == 404
    assert response.get_json() == {"error": "Resource not found"}


def test_update_task(client):
    add_task(client, "A")
    response = client.put("/api/tasks/1", json={"done": True}, headers=AUTH)
    assert response.status_code == 200
    assert response.get_json() == {"id": 1, "title": "A", "done": True}


def test_update_requires_api_key(client):
    add_task(client)
    response = client.put("/api/tasks/1", json={"done": True})
    assert response.status_code == 401


def test_delete_task(client):
    add_task(client)
    assert client.delete("/api/tasks/1", headers=AUTH).status_code == 204
    assert client.get("/api/tasks/1").status_code == 404


def test_filter_by_done(client):
    add_task(client, "A")
    add_task(client, "B")
    client.put("/api/tasks/1", json={"done": True}, headers=AUTH)

    done = client.get("/api/tasks?done=true").get_json()
    pending = client.get("/api/tasks?done=false").get_json()

    assert [t["title"] for t in done] == ["A"]
    assert [t["title"] for t in pending] == ["B"]
    assert client.get("/api/tasks?done=maybe").status_code == 400


def test_persistence_to_file(client, tmp_path):
    add_task(client, "Saved task")
    data = json.loads((tmp_path / "tasks.json").read_text(encoding="utf-8"))
    assert data == [{"id": 1, "title": "Saved task", "done": False}]


def test_corrupted_file_is_backed_up(client, tmp_path):
    (tmp_path / "tasks.json").write_text("{ bad json", encoding="utf-8")
    response = client.get("/api/tasks")
    assert response.status_code == 200
    assert response.get_json() == []
    assert (tmp_path / "tasks.json.bak").exists()


def test_server_key_not_configured(client, monkeypatch):
    monkeypatch.delenv("API_KEY")
    response = add_task(client)
    assert response.status_code == 500