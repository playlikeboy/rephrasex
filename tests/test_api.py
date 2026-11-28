import pytest

fastapi = pytest.importorskip("fastapi")
httpx = pytest.importorskip("httpx")
from fastapi.testclient import TestClient

from rephrasex.api.app import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_adapt_requires_rights():
    response = client.post("/v1/adapt", json={
        "text": "Some article text.",
        "language": "en",
        "rights_status": "research_only",
    })
    assert response.status_code == 403


def test_adapt_authorized_content():
    response = client.post("/v1/adapt", json={
        "text": "Use the tool in order to continue.",
        "language": "en",
        "mode": "simple",
        "rights_status": "owned",
    })
    assert response.status_code == 200
    assert response.json()["text"] == "Use the tool to continue."
    assert response.json()["review_required"] is True
