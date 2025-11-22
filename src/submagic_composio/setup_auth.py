import logging
from composio import Composio
from .config import Config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("submagic_setup_auth")

def setup_auth_config():
    """
    Create the authentication configuration (Integration) for Submagic toolkit.
    This allows users to input their API key via Composio.
    """
    try:
        # Validate config to ensure COMPOSIO_API_KEY is present
        Config.validate()
        
        logger.info("Initializing Composio client...")
        client = Composio(api_key=Config.COMPOSIO_API_KEY)
        
        logger.info("Creating Integration for 'submagic'...")
        
        # Use integrations.create instead of auth_configs.create
        # Note: app_id="submagic" assumes a custom app/toolkit named "submagic" exists 
        # or can be associated. If this fails, we might need to register the App first.
        
        integration = client.integrations.create(
            app_id="submagic", 
            name="Submagic Integration",
            auth_mode="API_KEY",
            auth_config={
                "fields": {
                    "api_key": {
                        "required": True,
                        "description": "Submagic API Key from https://app.submagic.co/settings/api"
                    }
                }
            },
            force_new_integration=True 
        )
        
        logger.info("✅ Integration created successfully!")
        logger.info(f"Integration ID: {integration.id}")
        logger.info("Use this ID to initiate user connections.")
        
        return integration.id
        
    except Exception as e:
        logger.error(f"❌ Failed to create integration: {str(e)}")
        raise

if __name__ == "__main__":
    setup_auth_config()
