import os
import logging
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=getattr(logging, os.getenv("LOG_LEVEL", "INFO").upper()),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("submagic_composio")

class Config:
    """Application configuration."""
    COMPOSIO_API_KEY = os.getenv("COMPOSIO_API_KEY")
    SUBMAGIC_API_KEY = os.getenv("SUBMAGIC_API_KEY") # Optional in prod
    ENVIRONMENT = os.getenv("ENVIRONMENT", "production")

    @classmethod
    def validate(cls):
        """Validate required configuration."""
        if not cls.COMPOSIO_API_KEY:
            raise ValueError("COMPOSIO_API_KEY environment variable is required.")
        logger.info(f"Configuration loaded (Environment: {cls.ENVIRONMENT})")

