import pytest
from unittest.mock import AsyncMock, patch
from src.submagic_composio.tools.export_project import submagic_export_project
from src.submagic_composio.tools.create_magic_clips import submagic_create_magic_clips
from src.submagic_composio.models.inputs import ExportProjectInput, CreateMagicClipsInput

@pytest.mark.asyncio
async def test_export_project_success():
    with patch("src.submagic_composio.tools.export_project.client.request", new_callable=AsyncMock) as mock_request:
        mock_request.return_value = {"status": "exporting"}
        
        auth = {"api_key": "test"}
        request_data = ExportProjectInput(
            project_id="proj_123",
            width=1920,
            height=1080
        )
        
        result = await submagic_export_project(request_data, None, auth)
        
        assert "data" in result
        assert "Export Started Successfully" in result["data"]
        
        # Verify params
        mock_request.assert_called_once()
        args, kwargs = mock_request.call_args
        assert kwargs["data"]["width"] == 1920

@pytest.mark.asyncio
async def test_magic_clips_success():
    with patch("src.submagic_composio.tools.create_magic_clips.client.request", new_callable=AsyncMock) as mock_request:
        mock_request.return_value = {
            "id": "clips_123",
            "status": "processing"
        }
        
        auth = {"api_key": "test"}
        request_data = CreateMagicClipsInput(
            title="Viral Clips",
            youtube_url="http://youtube.com/v/123",
            language="en",
            min_clip_length=15,
            max_clip_length=60
        )
        
        result = await submagic_create_magic_clips(request_data, None, auth)
        
        assert "data" in result
        assert "Magic Clips Generation Started" in result["data"]
        assert "clips_123" in result["data"]

@pytest.mark.asyncio
async def test_magic_clips_validation_failure():
    auth = {"api_key": "test"}
    request_data = CreateMagicClipsInput(
        title="Bad Clips",
        youtube_url="http://youtube.com/v/123",
        language="en",
        min_clip_length=60,
        max_clip_length=30  # Invalid: min > max
    )
    
    result = await submagic_create_magic_clips(request_data, None, auth)
    
    assert "error" in result
    assert "Invalid clip lengths" in result["error"]

