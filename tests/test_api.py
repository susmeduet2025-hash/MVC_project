# চালাতে: cd backend && pip install pytest httpx && python -m pytest
# MySQL লাগে না, সাময়িক SQLite file ব্যবহার করে
import os
import sys
import tempfile

os.environ["DATABASE_URL"] = "sqlite:///" + os.path.join(tempfile.mkdtemp(), "test.db")
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from fastapi.testclient import TestClient  # noqa: E402
from main import app  # noqa: E402

client = TestClient(app)
GOOD = {"name": "Rahim", "age": 20, "mail": "rahim@gmail.com", "roll": "101",
        "session": "2024-25", "english_score": 85, "math_score": 78, "history_score": 90}


def test_crud_flow():
    r = client.post("/student/", json=GOOD)
    assert r.status_code == 201
    assert r.json()["average"] == 84.33 and r.json()["comment"] == "Excellent"

    assert client.post("/student/", json=GOOD).status_code == 409  # duplicate roll
    assert client.get("/student/101").json()["name"] == "Rahim"
    assert client.get("/student/999").status_code == 404

    r = client.patch("/student/101", json={"math_score": 30})
    assert r.json()["average"] == 68.33 and r.json()["comment"] == "Good"
    assert client.patch("/student/999", json={"name": "x"}).status_code == 404

    sid = client.get("/student/101").json()["id"]
    assert client.delete(f"/student/{sid}").status_code == 200
    assert client.delete(f"/student/{sid}").status_code == 404
    assert client.get("/student/").json() == []


def test_validation():
    bad = [{"age": 17}, {"age": 31}, {"mail": "abc"}, {"math_score": 101},
           {"english_score": -1}, {"name": "   "}, {"roll": ""}]
    for change in bad:
        assert client.post("/student/", json={**GOOD, "roll": "200", **change}).status_code == 422, change


def test_roll_is_trimmed():
    client.post("/student/", json={**GOOD, "roll": " 300 "})
    assert client.get("/student/300").status_code == 200
