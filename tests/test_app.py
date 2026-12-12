import pytest

from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app({"TESTING": True, "DATABASE": str(tmp_path / "t.db")})
    return app.test_client()


def test_add_toggle_delete(client):
    assert b"No sessions yet" in client.get("/").data

    r = client.post("/add", data={"day": "2026-12-12", "week": "1", "topic": "Day 1 basics", "minutes": "90"},
                    follow_redirects=True)
    assert b"Day 1 basics" in r.data and b"1.5" in r.data

    r = client.post("/toggle/1", follow_redirects=True)
    assert b"1/1" in r.data

    assert b"Day 1 basics" not in client.get("/?week=2").data

    r = client.post("/delete/1", follow_redirects=True)
    assert b"Day 1 basics" not in r.data


def test_add_validation(client):
    r = client.post("/add", data={"week": "1", "topic": "", "minutes": "abc"}, follow_redirects=True)
    assert b"required" in r.data
