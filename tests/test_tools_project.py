import pytest
from unittest.mock import AsyncMock, patch
from src.submagic_composio.tools.create_project import submagic_create_project
from src.submagic_composio.tools.get_project import submagic_get_project
from src.submagic_composio.tools.update_project import submagic_update_project
from src.submagic_composio.models.inputs import CreateProjectInput, GetProjectInput, UpdateProjectInput

@pytest.mark.asyncio
async def test_create_project_success():
    with patch("src.submagic_composio.tools.create_project.client.request", new_callable=AsyncMock) as mock_request:
        mock_request.return_value = {
            "id": "proj_123",
            "status": "processing",
            "title": "Test Video"
        }
        
        auth = {"api_key": "test"}
        request_data = CreateProjectInput(
            title="Test Video",
            language="en",
            video_url="http://test.com/video.mp4"
        )
        
        result = await submagic_create_project(request_data, None, auth)
        
        assert "data" in result
        assert "proj_123" in result["data"]
        
        # Verify API call params
        mock_request.assert_called_once()
        args, kwargs = mock_request.call_args
        assert kwargs["data"]["title"] == "Test Video"

@pytest.mark.asyncio
async def test_get_project_success():
    with patch("src.submagic_composio.tools.get_project.client.request", new_callable=AsyncMock) as mock_request:
        mock_request.return_value = {
            "id": "proj_123",
            "status": "completed",
            "title": "Test Video"
        }
        
        auth = {"api_key": "test"}
        request_data = GetProjectInput(project_id="proj_123")
        
        result = await submagic_get_project(request_data, None, auth)
        
        assert "data" in result
        assert "Completed" in result["data"]

@pytest.mark.asyncio
async def test_update_project_success():
    with patch("src.submagic_composio.tools.update_project.client.request", new_callable=AsyncMock) as mock_request:
        mock_request.return_value = {"status": "updated"}
        
        auth = {"api_key": "test"}
        request_data = UpdateProjectInput(
            project_id="proj_123",
            remove_silence_pace="fast"
        )
        
        result = await submagic_update_project(request_data, None, auth)
        
        assert "data" in result
        assert "Updated Successfully" in result["data"]
        
        # Verify API call params
        mock_request.assert_called_once()
        args, kwargs = mock_request.call_args
        assert kwargs["data"]["removeSilencePace"] == "fast"

