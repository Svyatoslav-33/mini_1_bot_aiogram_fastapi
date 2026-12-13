import httpx
import pytest

from app.main import app


@pytest.mark.asyncio
async def test_health_and_root_routes():
    async with app.router.lifespan_context(app), httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        root = await client.get("/")
        health = await client.get("/health")

    assert root.status_code == 200
    assert root.json()["docs"] == "/docs"
    assert health.json()["status"] == "ok"
    assert health.json()["telegram_bot_enabled"] is False
