from ..client.submagic_api import SubmagicClient
from ..models.inputs import CreateProjectInput
from ..models.responses import format_project_response, truncate_text
from ..config import Config

client = SubmagicClient()

async def submagic_create_project(
    title: str,
    language: str,
    video_url: str,
    template_name: str = None,
    user_theme_id: str = None,
    webhook_url: str = None,
    dictionary: list[str] = None,
    magic_zooms: bool = True,
    magic_brolls: bool = True,
    magic_brolls_percentage: int = 75,
    remove_silence_pace: str = "medium",
    remove_bad_takes: bool = True
) -> dict:
    """
    Create a new video project with AI-powered captions and effects.
    
    Args:
        title: Descriptive project title (1-100 characters)
        language: Language code (get from submagic_list_languages)
        video_url: Public URL to video file (must be accessible)
        template_name: Styling template (get from submagic_list_templates)
        user_theme_id: Custom theme UUID (cannot use with template_name)
        webhook_url: URL for completion notification
        dictionary: Custom words for better transcription accuracy
        magic_zooms: Enable AI-powered dynamic zooms (default: true)
        magic_brolls: Auto-insert B-roll footage (default: true)
        magic_brolls_percentage: B-roll coverage 0-100% (default: 75)
        remove_silence_pace: Silence removal speed: natural/fast/extra-fast (default: natural)
        remove_bad_takes: Remove filler words automatically (default: true)
    """
    try:
        # Build request object manually or use Pydantic validation
        request = CreateProjectInput(
            title=title,
            language=language,
            video_url=video_url,
            template_name=template_name,
            user_theme_id=user_theme_id,
            webhook_url=webhook_url,
            dictionary=dictionary,
            magic_zooms=magic_zooms,
            magic_brolls=magic_brolls,
            magic_brolls_percentage=magic_brolls_percentage,
            remove_silence_pace=remove_silence_pace,
            remove_bad_takes=remove_bad_takes
        )

        api_key = Config.SUBMAGIC_API_KEY
        if not api_key:
            return {"error": "Submagic API key not configured on server."}
            
        # Prepare request body
        # API expects camelCase keys, Pydantic model uses snake_case
        
        api_body = {
            "title": request.title,
            "language": request.language,
            "videoUrl": request.video_url,
            "magicZooms": request.magic_zooms,
            "magicBrolls": request.magic_brolls,
            "magicBrollsPercentage": request.magic_brolls_percentage,
            "removeSilencePace": request.remove_silence_pace,
            "removeBadTakes": request.remove_bad_takes
        }
        
        if request.template_name:
            api_body["templateName"] = request.template_name
        if request.user_theme_id:
            api_body["userThemeId"] = request.user_theme_id
        if request.webhook_url:
            api_body["webhookUrl"] = request.webhook_url
        if request.dictionary:
            api_body["dictionary"] = request.dictionary
            
        result = await client.request("POST", "projects", api_key=api_key, data=api_body)
        
        if "error" in result:
            return {
                "error": result["error"],
                "message": result.get("message", ""),
                "suggestion": result.get("suggestion", "")
            }
            
        formatted_output = format_project_response(result, detail_level="detailed")
        
        output = f"""{formatted_output}

## Next Steps
1. Save the project ID: `{result.get('id')}`
2. Check processing status with: `submagic_get_project("{result.get('id')}")`
3. Once status is "completed", use `submagic_export_project` to download

**Processing Time:** Usually 2-10 minutes depending on video length
**Status Check:** Poll every 30-60 seconds until complete
"""
        
        return {"data": truncate_text(output)}
        
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}

