from ..client.submagic_api import SubmagicClient
from ..models.inputs import ExportProjectInput
from ..models.responses import truncate_text
from ..config import Config

client = SubmagicClient()

async def submagic_export_project(
    project_id: str,
    fps: int = None,
    width: int = None,
    height: int = None,
    webhook_url: str = None
) -> dict:
    """
    Export and download a completed project video.
    
    Args:
        project_id: UUID of completed project
        fps: Frames per second (1-60).
        width: Video width in pixels (100-4000).
        height: Video height in pixels (100-4000).
        webhook_url: URL to receive notification when export completes
    """
    try:
        request = ExportProjectInput(
            project_id=project_id,
            fps=fps,
            width=width,
            height=height,
            webhook_url=webhook_url
        )

        api_key = Config.SUBMAGIC_API_KEY
        if not api_key:
            return {"error": "Submagic API key not configured on server."}
            
        # Build export body
        export_body = {}
        if request.fps is not None:
            export_body["fps"] = request.fps
        if request.width is not None:
            export_body["width"] = request.width
        if request.height is not None:
            export_body["height"] = request.height
        if request.webhook_url is not None:
            export_body["webhookUrl"] = request.webhook_url
            
        result = await client.request("POST", f"projects/{request.project_id}/export", api_key=api_key, data=export_body)
        
        if "error" in result:
            return {
                "error": result["error"],
                "message": result.get("message", ""),
                "suggestion": result.get("suggestion", "")
            }
            
        output = f"""# Export Started Successfully

**Project ID:** {request.project_id}
**Status:** {result.get('status', 'exporting')}

## Export Settings
- **FPS:** {request.fps or 'Project default'}
- **Width:** {request.width or 'Project default'}
- **Height:** {request.height or 'Project default'}
- **Webhook:** {request.webhook_url or 'None'}

## Next Steps
1. The export process is asynchronous and will take a few minutes
2. Monitor progress with: `submagic_get_project("{request.project_id}")`
3. Once complete, the project will have `downloadUrl` and `directUrl` fields
"""
        
        return {"data": truncate_text(output)}
        
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}

