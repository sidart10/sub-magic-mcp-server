import logging
from mcp.server.fastmcp import FastMCP
from .config import Config

# Import tools
from .tools.list_languages import submagic_list_languages
from .tools.list_templates import submagic_list_templates
from .tools.create_project import submagic_create_project
from .tools.get_project import submagic_get_project
from .tools.update_project import submagic_update_project
from .tools.export_project import submagic_export_project
from .tools.create_magic_clips import submagic_create_magic_clips

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger("submagic_composio")

# Initialize FastMCP
mcp = FastMCP("submagic-mcp-server")

# Register tools
logger.info("Registering tools...")
mcp.tool()(submagic_list_languages)
mcp.tool()(submagic_list_templates)
mcp.tool()(submagic_create_project)
mcp.tool()(submagic_get_project)
mcp.tool()(submagic_update_project)
mcp.tool()(submagic_export_project)
mcp.tool()(submagic_create_magic_clips)

logger.info("Tools registered successfully.")

# Expose ASGI app for Uvicorn (SSE transport)
# Railway will use this
app = mcp.sse_app()

def main():
    """Main entry point for local testing (stdio)."""
    logger.info("Starting Submagic MCP Server (Stdio Mode)...")
    # Check config
    try:
        Config.validate()
    except ValueError as e:
        logger.error(f"Configuration Error: {e}")
        return

    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()
