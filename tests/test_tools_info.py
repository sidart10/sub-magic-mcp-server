import pytest
from unittest.mock import AsyncMock, patch
from src.submagic_composio.tools.list_languages import submagic_list_languages
from src.submagic_composio.tools.list_templates import submagic_list_templates

@pytest.mark.asyncio
async def test_list_languages_success():
    with patch("src.submagic_composio.tools.list_languages.client.request", new_callable=AsyncMock) as mock_request:
        mock_request.return_value = {
            "languages": [
                {"code": "en", "name": "English"},
                {"code": "es", "name": "Spanish"}
            ]
        }
        
        auth = {"api_key": "test"}
        result = await submagic_list_languages(None, auth)
        
        assert "data" in result
        assert "# Supported Languages (2 total)" in result["data"]
        assert "**en** - English" in result["data"]
        assert "**es** - Spanish" in result["data"]

@pytest.mark.asyncio
async def test_list_languages_no_auth():
    result = await submagic_list_languages(None, {})
    assert "error" in result
    assert "Submagic API key not configured" in result["error"]

@pytest.mark.asyncio
async def test_list_templates_success():
    with patch("src.submagic_composio.tools.list_templates.client.request", new_callable=AsyncMock) as mock_request:
        mock_request.return_value = {
            "templates": ["Sara", "Hormozi 1", "Hormozi 2", "Beast"]
        }
        
        auth = {"api_key": "test"}
        result = await submagic_list_templates(None, auth)
        
        assert "data" in result
        assert "## Hormozi Series" in result["data"]
        assert "- `Hormozi 1`" in result["data"]
        assert "## Other Styles" in result["data"]
        assert "- `Sara`" in result["data"]

@pytest.mark.asyncio
async def test_list_templates_api_error():
    with patch("src.submagic_composio.tools.list_templates.client.request", new_callable=AsyncMock) as mock_request:
        mock_request.return_value = {
            "error": "API Error",
            "message": "Something went wrong"
        }
        
        auth = {"api_key": "test"}
        result = await submagic_list_templates(None, auth)
        
        assert "error" in result
        assert result["error"] == "API Error"
        assert result["message"] == "Something went wrong"

