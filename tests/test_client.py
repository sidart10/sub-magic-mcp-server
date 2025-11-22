import pytest
from src.submagic_composio.client.submagic_api import SubmagicClient
import httpx
from unittest.mock import AsyncMock, patch

@pytest.fixture
def client():
    return SubmagicClient(base_url="https://api.test.com")

@pytest.mark.asyncio
async def test_request_success(client):
    with patch("httpx.AsyncClient.request", new_callable=AsyncMock) as mock_request:
        mock_response = AsyncMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"id": "123"}
        mock_request.return_value = mock_response
        
        result = await client.request("GET", "projects", api_key="test_key")
        
        assert result == {"id": "123"}
        mock_request.assert_called_once()
        # Verify headers
        kwargs = mock_request.call_args.kwargs
        assert kwargs["headers"]["x-api-key"] == "test_key"

@pytest.mark.asyncio
async def test_request_429_rate_limit(client):
    with patch("httpx.AsyncClient.request", new_callable=AsyncMock) as mock_request:
        mock_response = AsyncMock()
        mock_response.status_code = 429
        mock_request.return_value = mock_response
        
        result = await client.request("GET", "projects", api_key="test_key")
        
        assert "error" in result
        assert result["error"] == "Rate limit exceeded"

@pytest.mark.asyncio
async def test_request_401_auth_error(client):
    with patch("httpx.AsyncClient.request", new_callable=AsyncMock) as mock_request:
        mock_response = AsyncMock()
        mock_response.status_code = 401
        mock_request.return_value = mock_response
        
        result = await client.request("GET", "projects", api_key="test_key")
        
        assert "error" in result
        assert result["error"] == "Authentication failed"

