import pytest

from app import create_app


@pytest.fixture
def client():
    return create_app().test_client()


def test_home(client):
    res = client.get("/")
    assert res.status_code == 200
    assert res.get_json()["message"] == "Hello from Flask!"


def test_health(client):
    res = client.get("/health")
    assert res.get_json() == {"status": "ok"}


def test_add_and_list_tasks(client):
    res = client.post("/tasks", json={"title": "learn CI"})
    assert res.status_code == 201
    assert res.get_json()["id"] == 1

    res = client.get("/tasks")
    assert res.get_json() == [{"id": 1, "title": "learn CI"}]


def test_add_task_without_title(client):
    res = client.post("/tasks", json={})
    assert res.status_code == 400
