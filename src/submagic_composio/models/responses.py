from typing import Dict, Any

CHARACTER_LIMIT = 25000

def truncate_text(text: str, max_length: int = CHARACTER_LIMIT) -> str:
    """Truncate text to maximum length with ellipsis."""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."

def format_project_response(project: Dict[str, Any], detail_level: str = "summary") -> str:
    """
    Format project data for LLM consumption.
    
    Args:
        project: Project data from API
        detail_level: "summary" or "detailed"
        
    Returns:
        Formatted markdown string
    """
    if detail_level == "summary":
        return f"""# Project: {project.get('title', 'Untitled')}

**ID:** `{project.get('id')}`
**Status:** {project.get('status', 'unknown')}
**Language:** {project.get('language', 'unknown')}
**Template:** {project.get('templateName', 'default')}
**Created:** {project.get('createdAt', 'unknown')}

**Features Enabled:**
- Magic Zooms: {'✓' if project.get('magicZooms') else '✗'}
- Magic B-rolls: {'✓' if project.get('magicBrolls') else '✗'}
- Remove Bad Takes: {'✓' if project.get('removeBadTakes') else '✗'}
"""
    
    # Detailed format
    output = f"""# Project Details: {project.get('title', 'Untitled')}

## Basic Information
- **Project ID:** `{project.get('id')}`
- **Status:** {project.get('status', 'unknown')}
- **Language:** {project.get('language', 'unknown')}
- **Created:** {project.get('createdAt', 'unknown')}
- **Updated:** {project.get('updatedAt', 'unknown')}

## Styling
- **Template:** {project.get('templateName', 'default')}
- **User Theme ID:** {project.get('userThemeId', 'none')}

## AI Features
- **Magic Zooms:** {'Enabled' if project.get('magicZooms') else 'Disabled'}
- **Magic B-rolls:** {'Enabled' if project.get('magicBrolls') else 'Disabled'}
- **B-roll Percentage:** {project.get('magicBrollsPercentage', 'N/A')}%
- **Remove Silence Pace:** {project.get('removeSilencePace', 'medium')}
- **Remove Bad Takes:** {'Enabled' if project.get('removeBadTakes') else 'Disabled'}

## Integration
- **Webhook URL:** {project.get('webhookUrl', 'none')}
"""
    
    if project.get('videoUrl'):
        output += f"\n**Video URL:** {project.get('videoUrl')}"
    
    if project.get('outputUrl'):
        output += f"\n\n## Output\n**Download URL:** {project.get('outputUrl')}"
    
    return truncate_text(output)

