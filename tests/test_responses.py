from src.submagic_composio.models.responses import format_project_response, truncate_text

def test_truncate_text():
    text = "hello world"
    assert truncate_text(text, 5) == "he..."
    assert truncate_text(text, 20) == "hello world"

def test_format_project_response_summary():
    project = {
        "id": "123",
        "title": "Test Project",
        "status": "completed",
        "language": "en",
        "templateName": "Sara",
        "createdAt": "2023-01-01",
        "magicZooms": True,
        "magicBrolls": False,
        "removeBadTakes": True
    }
    
    output = format_project_response(project, "summary")
    
    assert "# Project: Test Project" in output
    assert "**ID:** `123`" in output
    assert "Magic Zooms: ✓" in output
    assert "Magic B-rolls: ✗" in output

def test_format_project_response_detailed():
    project = {
        "id": "123",
        "title": "Test Project",
        "status": "completed",
        "videoUrl": "http://test.com/video.mp4",
        "outputUrl": "http://test.com/output.mp4"
    }
    
    output = format_project_response(project, "detailed")
    
    assert "# Project Details: Test Project" in output
    assert "**Video URL:** http://test.com/video.mp4" in output
    assert "**Download URL:** http://test.com/output.mp4" in output

