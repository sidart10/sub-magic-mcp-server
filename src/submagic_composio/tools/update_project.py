from ..client.submagic_api import SubmagicClient
from ..models.inputs import UpdateProjectInput
from ..models.responses import truncate_text
from ..config import Config

client = SubmagicClient()

async def submagic_update_project(
    project_id: str,
    remove_silence_pace: str = None,
    remove_bad_takes: bool = None,
    items: list[dict] = None
) -> dict:
    """
    Update an existing project with advanced editing features.
    
    Args:
        project_id: UUID of the project to update
        remove_silence_pace: Adjust silence removal - natural/fast/extra-fast
        remove_bad_takes: Enable AI removal of filler words like "um", "uh", "like"
        items: Array of custom B-roll clips to insert.
    """
    try:
        request = UpdateProjectInput(
            project_id=project_id,
            remove_silence_pace=remove_silence_pace,
            remove_bad_takes=remove_bad_takes,
            items=items
        )

        api_key = Config.SUBMAGIC_API_KEY
        if not api_key:
            return {"error": "Submagic API key not configured on server."}
            
        # Build update body
        update_body = {}
        
        if request.remove_silence_pace:
            update_body["removeSilencePace"] = request.remove_silence_pace
        
        if request.remove_bad_takes is not None:
            update_body["removeBadTakes"] = request.remove_bad_takes
            
        if request.items:
            update_body["items"] = [
                {
                    "startTime": item["startTime"],
                    "endTime": item["endTime"],
                    "userMediaId": item["userMediaId"]
                }
                for item in request.items
            ]
            
        if not update_body:
            return {"data": "No updates provided. Please specify at least one field to update."}
            
        result = await client.request("PUT", f"projects/{request.project_id}", api_key=api_key, data=update_body)
        
        if "error" in result:
            return {
                "error": result["error"],
                "message": result.get("message", ""),
                "suggestion": result.get("suggestion", "")
            }
            
        # Format response
        output = f"""# Project Updated Successfully

**Project ID:** {request.project_id}
**Status:** {result.get('status', 'updated')}

## Updates Applied:
"""
        if request.remove_silence_pace:
            output += f"- **Silence Removal:** {request.remove_silence_pace}\n"
        
        if request.remove_bad_takes is not None:
            output += f"- **Bad Takes Removal:** {'Enabled' if request.remove_bad_takes else 'Disabled'}\n"
            
        if request.items:
            output += f"- **Custom B-rolls:** {len(request.items)} clip(s) inserted\n"
            
        output += "\n## Next Steps\n1. Wait for processing if needed\n2. Re-export project to see changes"
        
        return {"data": truncate_text(output)}
        
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}

