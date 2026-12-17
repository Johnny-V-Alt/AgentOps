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
