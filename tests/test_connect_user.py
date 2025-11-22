import pytest
from unittest.mock import MagicMock, patch
from src.submagic_composio.connect_user import connect_user

@patch('src.submagic_composio.connect_user.Composio')
@patch('src.submagic_composio.connect_user.setup_auth_config')
@patch('src.submagic_composio.connect_user.Config')
def test_connect_user_success(mock_config, mock_setup_auth, mock_composio_class):
    # Setup mocks
    mock_setup_auth.return_value = "auth_123"
    
    mock_composio_instance = MagicMock()
    mock_composio_class.return_value = mock_composio_instance
    
    mock_connection = MagicMock()
    mock_connection.id = "conn_123"
    mock_connection.status = "ACTIVE"
    
    mock_composio_instance.connected_accounts.initiate.return_value = mock_connection
    
    mock_config.COMPOSIO_API_KEY = "test_key"
    
    # Run
    result = connect_user("sub_key", "test_user")
    
    # Verify
    assert result.id == "conn_123"
    mock_setup_auth.assert_called_once()
    
    mock_composio_instance.connected_accounts.initiate.assert_called_with(
        user_id="test_user",
        auth_config_id="auth_123",
        entity_id=None,
        config={
            "auth_scheme": "API_KEY",
            "val": {"api_key": "sub_key"}
        }
    )

@patch('src.submagic_composio.connect_user.Composio')
@patch('src.submagic_composio.connect_user.setup_auth_config')
@patch('src.submagic_composio.connect_user.Config')
def test_connect_user_failure(mock_config, mock_setup_auth, mock_composio_class):
    mock_setup_auth.return_value = "auth_123"
    
    mock_composio_instance = MagicMock()
    mock_composio_class.return_value = mock_composio_instance
    
    mock_connection = MagicMock()
    mock_connection.id = "conn_123"
    mock_connection.status = "FAILED"
    
    mock_composio_instance.connected_accounts.initiate.return_value = mock_connection
    
    with pytest.raises(Exception) as exc:
        connect_user("sub_key", "test_user")
    
    assert "Connection status is FAILED" in str(exc.value)

