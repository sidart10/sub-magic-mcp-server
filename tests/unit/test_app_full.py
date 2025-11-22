import pytest
from unittest.mock import MagicMock, patch
from src.submagic_composio.app import main

@pytest.mark.unit
@pytest.mark.p0
@pytest.mark.epic3
@pytest.mark.story3_3
def test_app_full_registration():
    """Test that app registers all tools and generates URL."""
    with patch('src.submagic_composio.app.Composio') as mock_composio_class, \
         patch('src.submagic_composio.app.Config') as mock_config, \
         patch('src.submagic_composio.app.asyncio') as mock_asyncio, \
         patch('sys.exit'):
        
        # Setup mocks
        mock_composio_instance = MagicMock()
        mock_composio_class.return_value = mock_composio_instance
        
        mock_server = MagicMock()
        mock_server.id = "server_123"
        mock_composio_instance.mcp.create.return_value = mock_server
        
        mock_instance = {"url": "https://test.url"}
        mock_composio_instance.mcp.generate.return_value = mock_instance
        
        mock_config.COMPOSIO_API_KEY = "test_key"
        mock_config.validate.return_value = None
        
        # Run main
        main()
        
        # Verify mcp.create called with tools
        _, kwargs = mock_composio_instance.mcp.create.call_args
        assert len(kwargs["custom_tools"]) == 7
        
        # Verify URL generation
        mock_composio_instance.mcp.generate.assert_called_with(
            user_id="sid",
            mcp_config_id="server_123"
        )

