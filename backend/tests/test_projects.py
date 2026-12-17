import pytest
from httpx import AsyncClient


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
