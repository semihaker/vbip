"""Integration tests for the FastAPI application."""

import pytest
from fastapi.testclient import TestClient

from app.api.dependencies import get_current_settings
from app.core.settings import Settings
from scripts.run_api import create_app


@pytest.fixture
def test_client(mock_settings: Settings) -> TestClient:
    """Provide a FastAPI TestClient."""
    app = create_app()

    # Override the settings dependency
    app.dependency_overrides[get_current_settings] = lambda: mock_settings

    return TestClient(app)


def test_health_endpoint(test_client: TestClient):
    response = test_client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data
    assert "timestamp" in data


def test_readiness_endpoint(test_client: TestClient):
    response = test_client.get("/api/v1/ready")
    assert response.status_code == 200
    data = response.json()
    assert data["ready"] is True
