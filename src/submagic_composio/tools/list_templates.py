from ..client.submagic_api import SubmagicClient
from ..models.responses import truncate_text
from ..config import Config

client = SubmagicClient()

async def submagic_list_templates() -> dict:
    """
    Get list of available video styling templates.
    
    Returns all pre-made templates that can be applied to projects.
    Popular templates include:
    - Hormozi series: High-energy business/marketing style
    - Sara: General social media optimized (default)
    - Beast: MrBeast-inspired style
    
    Returns:
        List of template names that can be used in submagic_create_project
    """
    try:
        api_key = Config.SUBMAGIC_API_KEY
        if not api_key:
            return {"error": "Submagic API key not configured on server."}
            
        result = await client.request("GET", "templates", api_key=api_key)
        
        if "error" in result:
            return {
                "error": result["error"],
                "message": result.get("message", ""),
                "suggestion": result.get("suggestion", "")
            }
        
        templates = result.get("templates", [])
        
        output = f"""# Available Templates ({len(templates)} total)

Choose a template name to apply professional styling to your videos:

"""
        
        hormozi_templates = [t for t in templates if 'hormozi' in t.lower()]
        other_templates = [t for t in templates if 'hormozi' not in t.lower()]
        
        if hormozi_templates:
            output += "## Hormozi Series (Business/Sales)\n"
            for template in sorted(hormozi_templates):
                output += f"- `{template}`\n"
            output += "\n"
        
        if other_templates:
            output += "## Other Styles\n"
            for template in sorted(other_templates):
                output += f"- `{template}`\n"
        
        output += """\n**Usage:** Pass the exact template name to `submagic_create_project`

**Note:** Template names are case-sensitive. If not specified, "Sara" is used by default."""
        
        return {"data": truncate_text(output)}
        
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}

