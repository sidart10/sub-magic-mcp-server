from ..client.submagic_api import SubmagicClient
from ..models.inputs import CreateMagicClipsInput
from ..models.responses import truncate_text
from ..config import Config

client = SubmagicClient()

async def submagic_create_magic_clips(
    title: str,
    youtube_url: str,
    language: str,
    webhook_url: str = None,
    user_theme_id: str = None,
    min_clip_length: int = 15,
    max_clip_length: int = 60
) -> dict:
    """
    Automatically generate viral short-form clips from a YouTube video with full control.
    
    Args:
        title: Project title for the clips collection
        youtube_url: Full YouTube URL
        language: Language code for captions
        webhook_url: URL to receive notification
        user_theme_id: UUID of custom branded theme
        min_clip_length: Minimum clip duration in seconds (15-300)
        max_clip_length: Maximum clip duration in seconds (15-300)
    """
    try:
        request = CreateMagicClipsInput(
            title=title,
            youtube_url=youtube_url,
            language=language,
            webhook_url=webhook_url,
            user_theme_id=user_theme_id,
            min_clip_length=min_clip_length,
            max_clip_length=max_clip_length
        )

        api_key = Config.SUBMAGIC_API_KEY
        if not api_key:
            return {"error": "Submagic API key not configured on server."}
            
        if request.min_clip_length > request.max_clip_length:
            return {"error": f"Invalid clip lengths: minClipLength ({request.min_clip_length}) must be <= maxClipLength ({request.max_clip_length})"}
            
        # Build request body
        request_body = {
            "title": request.title,
            "youtubeUrl": request.youtube_url,
            "language": request.language,
            "minClipLength": request.min_clip_length,
            "maxClipLength": request.max_clip_length
        }
        
        if request.webhook_url:
            request_body["webhookUrl"] = request.webhook_url
        if request.user_theme_id:
            request_body["userThemeId"] = request.user_theme_id
            
        result = await client.request("POST", "projects/magic-clips", api_key=api_key, data=request_body)
        
        if "error" in result:
            return {
                "error": result["error"],
                "message": result.get("message", ""),
                "suggestion": result.get("suggestion", "")
            }
            
        project_id = result.get('id', result.get('projectId', 'Unknown'))
        
        output = f"""# Magic Clips Generation Started

**Project ID:** `{project_id}`
**Title:** {request.title}
**Source:** {request.youtube_url}

## Configuration
- **Clip Length:** {request.min_clip_length}s to {request.max_clip_length}s
- **Language:** {request.language}
- **Theme:** {"Custom branded theme" if request.user_theme_id else "Default template"}
- **Webhook:** {"Configured" if request.webhook_url else "None"}

**Status:** {result.get('status', 'processing')}

## Next Steps
1. Wait 5-15 minutes for AI analysis and clip generation
2. Check status with: `submagic_get_project("{project_id}")`
"""
        
        return {"data": truncate_text(output)}
        
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}

