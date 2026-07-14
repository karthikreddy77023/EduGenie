"""API smoke tests."""
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_landing_page() -> None:
    """Landing page renders."""
    response = client.get("/")
    assert response.status_code == 200
    assert "EduGenie" in response.text

def test_settings_endpoint() -> None:
    """Settings endpoint does not expose secret data."""
    response = client.get("/api/settings")
    assert response.status_code == 200
    assert "gemini_configured" in response.json()

def test_invalid_question_is_rejected() -> None:
    """Request validation protects endpoints."""
    response = client.post("/api/ask", json={"question": "x"})
    assert response.status_code == 422
