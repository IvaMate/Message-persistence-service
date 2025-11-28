import pytest
from uuid import uuid4
from datetime import datetime, timezone

HEADERS = {"X-API-KEY": "secret-token-123"}

@pytest.mark.asyncio
async def test_create_message_success(client):
    payload = {
        "chat_id": str(uuid4()),
        "content": "Integration test content",
        "sent_at": datetime.now(timezone.utc).isoformat(),
        "role": "user"
    }
    
    response = await client.post("/messages/", json=payload, headers=HEADERS)
    
    assert response.status_code == 201
    data = response.json()
    assert data["content"] == payload["content"]
    assert "message_id" in data

@pytest.mark.asyncio
async def test_create_message_unauthorized(client):
    """Test 401 response when API key is missing or wrong."""
    payload = {
        "chat_id": str(uuid4()),
        "content": "Test",
        "sent_at": datetime.now(timezone.utc).isoformat(),
        "role": "user"
    }
    
    response = await client.post("/messages/", json=payload)
    assert response.status_code == 401
    
    response = await client.post("/messages/", json=payload, headers={"X-API-KEY": "wrong"})
    assert response.status_code == 401

@pytest.mark.asyncio
async def test_read_messages_pagination(client):
    for i in range(2):
        await client.post("/messages/", json={
            "chat_id": str(uuid4()),
            "content": f"msg {i}",
            "sent_at": datetime.now(timezone.utc).isoformat(),
            "role": "user"
        }, headers=HEADERS)

    response = await client.get("/messages/?limit=10", headers=HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

@pytest.mark.asyncio
async def test_get_message_by_id(client):
    payload = {
        "chat_id": str(uuid4()),
        "content": "To be fetched",
        "sent_at": datetime.now(timezone.utc).isoformat(),
        "role": "ai",
        "rating": True
    }
    create_res = await client.post("/messages/", json=payload, headers=HEADERS)
    msg_id = create_res.json()["message_id"]

    get_res = await client.get(f"/messages/{msg_id}", headers=HEADERS)
    assert get_res.status_code == 200
    assert get_res.json()["content"] == "To be fetched"

@pytest.mark.asyncio
async def test_update_message(client):
    payload = {
        "chat_id": str(uuid4()),
        "content": "Original",
        "sent_at": datetime.now(timezone.utc).isoformat(),
        "role": "ai"
    }
    create_res = await client.post("/messages/", json=payload, headers=HEADERS)
    msg_id = create_res.json()["message_id"]

    update_payload = {"content": "Updated content", "rating": False}
    update_res = await client.put(f"/messages/{msg_id}", json=update_payload, headers=HEADERS)
    
    assert update_res.status_code == 200
    assert update_res.json()["content"] == "Updated content"
    assert update_res.json()["rating"] is False

@pytest.mark.asyncio
async def test_delete_message(client):
    payload = {
        "chat_id": str(uuid4()),
        "content": "To delete",
        "sent_at": datetime.now(timezone.utc).isoformat(),
        "role": "user"
    }
    create_res = await client.post("/messages/", json=payload, headers=HEADERS)
    msg_id = create_res.json()["message_id"]

    del_res = await client.delete(f"/messages/{msg_id}", headers=HEADERS)
    assert del_res.status_code == 204

    get_res = await client.get(f"/messages/{msg_id}", headers=HEADERS)
    assert get_res.status_code == 404

@pytest.mark.asyncio
async def test_duplicate_message_id_conflict(client):
    """Test that creating a message with an existing ID returns 409."""
    msg_id = str(uuid4())
    payload = {
        "message_id": msg_id,
        "chat_id": str(uuid4()),
        "content": "First",
        "sent_at": datetime.now(timezone.utc).isoformat(),
        "role": "user"
    }
    
    await client.post("/messages/", json=payload, headers=HEADERS)
    
    response = await client.post("/messages/", json=payload, headers=HEADERS)
    assert response.status_code == 409
    assert response.json()["detail"] == "Message ID already exists"