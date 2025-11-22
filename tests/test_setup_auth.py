import pytest
from unittest.mock import MagicMock, patch
from src.submagic_composio.setup_auth import setup_auth_config

@patch('src.submagic_composio.setup_auth.Composio')
@patch('src.submagic_composio.setup_auth.Config')
def test_setup_auth_config_success(mock_config, mock_composio_class):
    # Setup mocks
    mock_composio_instance = MagicMock()
    mock_composio_class.return_value = mock_composio_instance
    
    mock_auth_config = MagicMock()
    mock_auth_config.id = "auth_123"
    mock_composio_instance.auth_configs.create.return_value = mock_auth_config
    
    mock_config.COMPOSIO_API_KEY = "test_key"
    
    # Run setup
    auth_id = setup_auth_config()
    
    # Verify
    assert auth_id == "auth_123"
    mock_config.validate.assert_called_once()
    mock_composio_instance.auth_configs.create.assert_called_once()
    
    # Verify create call args
    _, kwargs = mock_composio_instance.auth_configs.create.call_args
    assert kwargs["toolkit"] == "submagic"
    assert kwargs["options"]["auth_scheme"] == "API_KEY"
    assert "api_key" in kwargs["options"]["fields"]

@patch('src.submagic_composio.setup_auth.Config')
def test_setup_auth_config_config_fail(mock_config):
    mock_config.validate.side_effect = ValueError("Missing Key")
    
    with pytest.raises(ValueError):
        setup_auth_config()

