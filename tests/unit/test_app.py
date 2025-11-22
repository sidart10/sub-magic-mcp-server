import pytest
import os
from unittest.mock import MagicMock, patch
from src.submagic_composio.app import main
from src.submagic_composio.config import Config

@pytest.mark.unit
@pytest.mark.p0
@pytest.mark.epic1
@pytest.mark.story1_2
def test_app_initialization():
    """Test successful application initialization."""
    with patch('src.submagic_composio.app.Composio') as mock_composio_class, \
         patch('src.submagic_composio.app.Config') as mock_config, \
         patch('src.submagic_composio.app.asyncio') as mock_asyncio, \
         patch('sys.exit'):  # Prevent exit on success/failure
        
        # Setup mocks
        mock_composio_instance = MagicMock()
        mock_composio_class.return_value = mock_composio_instance
        mock_server = MagicMock()
        mock_server.id = "test_server_id"
        mock_composio_instance.mcp.create.return_value = mock_server
        
        # Mock Config.COMPOSIO_API_KEY
        mock_config.COMPOSIO_API_KEY = "test_key"
        mock_config.validate.return_value = None
        
        # Mock loop
        mock_loop = MagicMock()
        mock_asyncio.get_event_loop.return_value = mock_loop
        
        # Run main
        main()
        
        # Verify Config.validate called
        mock_config.validate.assert_called_once()
        
        # Verify Composio initialized with key
        mock_composio_class.assert_called_with(api_key="test_key")
        
        # Verify mcp.create called with empty lists
        mock_composio_instance.mcp.create.assert_called_with(
            name="submagic-mcp-server",
            toolkits=[],
            custom_tools=[]
        )
        
        # Verify loop run_forever called
        mock_loop.run_forever.assert_called_once()

@pytest.mark.unit
@pytest.mark.p1
@pytest.mark.epic1
@pytest.mark.story1_2
def test_missing_composio_api_key_raises_error():
    """Test that missing COMPOSIO_API_KEY causes application exit."""
    with patch('src.submagic_composio.app.Config') as mock_config, \
         patch('sys.exit') as mock_exit:
        
        # Mock validate to raise ValueError
        mock_config.validate.side_effect = ValueError("COMPOSIO_API_KEY environment variable is required.")
        
        # Run main
        main()
        
        # Verify sys.exit was called with error code 1
        mock_exit.assert_called_with(1)

