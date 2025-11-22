from ..client.submagic_api import SubmagicClient
from ..models.inputs import GetProjectInput
from ..models.responses import format_project_response, truncate_text
from ..config import Config

client = SubmagicClient()

async def submagic_get_project(project_id: str) -> dict:
    """
    Get detailed information about a specific project including processing status.
    
    Args:
        project_id: UUID of the project (from submagic_create_project)
    """
    try:
        # Build request manually or use Pydantic
        request = GetProjectInput(project_id=project_id)

        api_key = Config.SUBMAGIC_API_KEY
        if not api_key:
            return {"error": "Submagic API key not configured on server."}
            
        result = await client.request("GET", f"projects/{request.project_id}", api_key=api_key)
        
        if "error" in result:
            return {
                "error": result["error"],
                "message": result.get("message", ""),
                "suggestion": result.get("suggestion", "")
            }
            
        formatted_output = format_project_response(result, detail_level="detailed")
        
        status = result.get('status', 'unknown')
        
        if status == "processing":
            formatted_output += "\n\n**⏳ Status: Processing**\nCheck again in 30-60 seconds."
        elif status == "completed":
            formatted_output += "\n\n**✅ Status: Completed**\nReady to export! Use `submagic_export_project` to download."
        elif status == "failed":
            formatted_output += f"\n\n**❌ Status: Failed**\nError: {result.get('error', 'Unknown error')}"
            
        return {"data": truncate_text(formatted_output)}
        
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}

