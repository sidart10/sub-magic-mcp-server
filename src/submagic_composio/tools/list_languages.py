from ..client.submagic_api import SubmagicClient
from ..models.responses import truncate_text
from ..config import Config

client = SubmagicClient()

async def submagic_list_languages() -> dict:
    """
    Get list of supported languages for transcription and captions.
    
    Returns comprehensive list of 100+ language codes that can be used
    when creating projects. Useful for determining which language code
    to use for your video content.
    
    Returns:
        List of language codes with names (e.g., "en - English", "es - Spanish")
    """
    try:
        api_key = Config.SUBMAGIC_API_KEY
        if not api_key:
            return {"error": "Submagic API key not configured on server."}
            
        result = await client.request("GET", "languages", api_key=api_key)
        
        if "error" in result:
            return {
                "error": result["error"],
                "message": result.get("message", ""),
                "suggestion": result.get("suggestion", "")
            }
        
        languages = result.get("languages", [])
        
        output = f"""# Supported Languages ({len(languages)} total)

Available language codes for transcription and captions:

"""
        
        for lang in languages:
            if isinstance(lang, dict):
                code = lang.get('code', '')
                name = lang.get('name', '')
                output += f"- **{code}** - {name}\n"
            else:
                output += f"- {lang}\n"
        
        output += "\n**Usage:** Use the language code (e.g., 'en', 'es') when creating a project."
        
        return {"data": truncate_text(output)}
        
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}

