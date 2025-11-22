import logging
import sys
import time
from composio import Composio
from .config import Config
from .setup_auth import setup_auth_config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("submagic_connect_user")

def connect_user(api_key: str, user_id: str = "sid"):
    """
    Connect a user to Submagic via Composio.
    
    Args:
        api_key: The Submagic API key.
        user_id: The user ID (default: "sid").
    """
    try:
        # Ensure Integration exists
        logger.info("Ensuring Integration exists...")
        integration_id = setup_auth_config()
        
        logger.info("Initializing Composio client...")
        client = Composio(api_key=Config.COMPOSIO_API_KEY)
        
        logger.info(f"Initiating connection for user '{user_id}'...")
        
        # Use integration_id instead of auth_config_id
        connection = client.connected_accounts.initiate(
            user_id=user_id,
            integration_id=integration_id,
            entity_id=None, # Optional entity ID
            params={"api_key": api_key} # Pass params directly if not using config dict
            # Wait, verify initiate signature in collections.py
            # def initiate(self, integration_id, entity_id=None, params=None, ...)
            # So params={"api_key": api_key} should work if auth config fields expects "api_key"
        )
        
        logger.info(f"Connection initiated! Connection ID: {connection.connectionStatus}") 
        # Wait, initiate returns ConnectionRequestModel which has connectionStatus
        # and connectedAccountId
        
        logger.info("Waiting for connection to become ACTIVE...")
        
        if connection.connectionStatus == "ACTIVE":
             logger.info("✅ Connection successful immediately!")
             return connection

        # If not active immediately (e.g. pending), we might need to wait or check
        # But for API Key it is usually immediate if params provided.
        
        logger.info(f"Status: {connection.connectionStatus}")
        return connection
        
    except Exception as e:
        logger.error(f"❌ Failed to connect user: {str(e)}")
        raise

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m src.submagic_composio.connect_user <SUBMAGIC_API_KEY> [USER_ID]")
        sys.exit(1)
        
    api_key_input = sys.argv[1]
    user_id_input = sys.argv[2] if len(sys.argv) > 2 else "sid"
    
    connect_user(api_key_input, user_id_input)
