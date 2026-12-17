import uuid
from datetime import datetime, timezone

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.trace import Trace


async def test_create_project(client: AsyncClient):
    payload = {
        "name": "Test Agent",
        "description": "A project for automated testing.",
    }

    response = await client.post(
        "/api/v1/projects",
        json=payload,
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == payload["name"]
    assert data["description"] == payload["description"]
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data


async def test_list_projects(client: AsyncClient):
    # Arrange
    created_ids = set()

    for i in range(3):
        response = await client.post(
            "/api/v1/projects",
            json={"name": f"Test Agent {i}"},
        )
        assert response.status_code == 201
        created_ids.add(response.json()["id"])

    # Act
    response = await client.get("/api/v1/projects")

    # Assert
    assert response.status_code == 200

    data = response.json()

    assert len(data) == 3
    assert {project["id"] for project in data} == created_ids


async def test_project_pagination(client: AsyncClient):
    # Arrange
    for i in range(3):
        response = await client.post(
            "/api/v1/projects",
            json={"name": f"Test Agent {i}"},
        )
        assert response.status_code == 201

    # Act
    first_page = await client.get(
        "/api/v1/projects",
        params={"offset": 0, "limit": 2},
    )

    second_page = await client.get(
        "/api/v1/projects",
        params={"offset": 2, "limit": 2},
    )

    # Assert
    assert first_page.status_code == 200
    assert second_page.status_code == 200

    assert len(first_page.json()) == 2
    assert len(second_page.json()) == 1

    first_ids = {p["id"] for p in first_page.json()}
    second_ids = {p["id"] for p in second_page.json()}

    assert first_ids.isdisjoint(second_ids)


@pytest.mark.parametrize(
    "offset, limit, invalid_field",
    [
        (-1, 20, "offset"),
        (0, 0, "limit"),
        (0, 101, "limit"),
    ],
)
async def test_invalid_pagination(
    client: AsyncClient,
    offset: int,
    limit: int,
    invalid_field: str,
):
    response = await client.get(
        "/api/v1/projects",
        params={"offset": offset, "limit": limit},
    )

    assert response.status_code == 422

    errors = response.json()["detail"]

    assert any(error["loc"] == ["query", invalid_field] for error in errors)


async def test_get_project_by_id(client: AsyncClient):
    # Arrange
    payload = {
        "name": "Test Agent",
        "description": "Test project details.",
    }

    created = await client.post(
        "/api/v1/projects",
        json=payload,
    )

    assert created.status_code == 201

    project_id = created.json()["id"]

    # Act
    response = await client.get(f"/api/v1/projects/{project_id}")

    # Assert
    assert response.status_code == 200
    assert response.json() == created.json()


async def test_get_nonexistent_project(client: AsyncClient):
    project_id = "00000000-0000-0000-0000-000000000000"

    response = await client.get(f"/api/v1/projects/{project_id}")

    assert response.status_code == 404
    assert response.json()["detail"] == "Project not found"


@pytest.mark.parametrize(
    "payload",
    [
        {"name": "Updated Agent"},
        {"description": "Updated description"},
        {"description": None},
    ],
)
async def test_update_project(
    client: AsyncClient,
    created_project: dict,
    payload: dict,
):
    project_id = created_project["id"]

    response = await client.patch(
        f"/api/v1/projects/{project_id}",
        json=payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == project_id
    assert data["created_at"] == created_project["created_at"]

    for field in ("name", "description"):
        expected = payload.get(field, created_project[field])
        assert data[field] == expected


@pytest.fixture
async def created_project(client: AsyncClient) -> dict:
    response = await client.post(
        "/api/v1/projects",
        json={
            "name": "Test Agent",
            "description": "Original description",
        },
    )

    assert response.status_code == 201

    return response.json()


@pytest.mark.parametrize("project_id", ["123", "invalid-id"])
async def test_get_invalid_project_id(
    client: AsyncClient,
    project_id: str,
):
    response = await client.get(f"/api/v1/projects/{project_id}")

    assert response.status_code == 422


@pytest.mark.parametrize(
    "payload",
    [
        {"name": ""},
        {"name": "   "},
        {"name": None},
        {"price": 100},
    ],
)
async def test_invalid_project_update(
    client: AsyncClient,
    created_project: dict,
    payload: dict,
):
    project_id = created_project["id"]

    response = await client.patch(
        f"/api/v1/projects/{project_id}",
        json=payload,
    )

    assert response.status_code == 422


async def test_update_nonexistent_project(client: AsyncClient):
    project_id = "00000000-0000-0000-0000-000000000000"

    response = await client.patch(
        f"/api/v1/projects/{project_id}",
        json={"name": "Updated Agent"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Project not found"


async def test_delete_project(
    client: AsyncClient,
    created_project: dict,
):
    project_id = created_project["id"]

    response = await client.delete(f"/api/v1/projects/{project_id}")

    assert response.status_code == 204
    assert response.content == b""

    response = await client.get(f"/api/v1/projects/{project_id}")

    assert response.status_code == 404


async def test_delete_nonexistent_project(client: AsyncClient):
    project_id = "00000000-0000-0000-0000-000000000000"

    response = await client.delete(f"/api/v1/projects/{project_id}")

    assert response.status_code == 404
    assert response.json()["detail"] == "Project not found"


async def test_delete_project_with_traces(
    client: AsyncClient,
    created_project: dict,
    db_session: AsyncSession,
):
    project_id = created_project["id"]

    trace = Trace(
        project_id=uuid.UUID(project_id),
        trace_id=uuid.uuid4().hex,
        name="Test Trace",
        status="running",
        started_at=datetime.now(timezone.utc),
    )

    db_session.add(trace)
    await db_session.commit()

    response = await client.delete(f"/api/v1/projects/{project_id}")

    assert response.status_code == 409

    response = await client.get(f"/api/v1/projects/{project_id}")

    assert response.status_code == 200
