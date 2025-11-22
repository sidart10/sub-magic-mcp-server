"""
Pytest configuration and shared fixtures

This file contains:
- Shared fixtures used across multiple test files
- Test configuration hooks
- Custom pytest plugins

Fixtures defined here are automatically available to all tests.
"""

import os
import sys
import pytest
from pathlib import Path
from typing import Dict, Any


# Add src/ to Python path so we can import our modules
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))


@pytest.fixture
def project_root() -> Path:
    """
    Fixture that provides the project root directory path.
    
    Returns:
        Path: Path object pointing to project root
        
    Example:
        def test_something(project_root):
            config_file = project_root / "pyproject.toml"
            assert config_file.exists()
    """
    return PROJECT_ROOT


@pytest.fixture
def mock_env_vars(monkeypatch) -> Dict[str, str]:
    """
    Fixture that provides mock environment variables for testing.
    
    Sets up safe test values for:
    - COMPOSIO_API_KEY
    - SUBMAGIC_API_KEY
    - TEST_MODE
    
    Args:
        monkeypatch: Pytest's monkeypatch fixture
        
    Returns:
        Dict of environment variable names and values
        
    Example:
        def test_something(mock_env_vars):
            from submagic_composio.app import get_composio_api_key
            api_key = get_composio_api_key()
            assert api_key == mock_env_vars["COMPOSIO_API_KEY"]
    """
    env_vars = {
        "COMPOSIO_API_KEY": "test_composio_key_12345",
        "SUBMAGIC_API_KEY": "test_submagic_key_67890",
        "TEST_MODE": "true",
        "DEBUG": "false"
    }
    
    for key, value in env_vars.items():
        monkeypatch.setenv(key, value)
    
    return env_vars


@pytest.fixture
def mock_composio_client():
    """
    Fixture that provides a mock Composio client for testing.
    
    This mock client simulates Composio SDK behavior without
    making actual API calls.
    
    Returns:
        Mock Composio client object
        
    Example:
        def test_something(mock_composio_client):
            # Use mock client instead of real one
            result = await mock_composio_client.get_tools()
            assert len(result) == 7
    """
    # TODO: Implement actual mock in Story 1.3
    # For now, return None - will be replaced with proper mock
    return None


@pytest.fixture
def mock_submagic_api_responses():
    """
    Fixture that provides mock Submagic API responses.
    
    Contains sample responses for all Submagic API endpoints
    used in tests to avoid making real API calls.
    
    Returns:
        Dict of endpoint -> response mappings
        
    Example:
        def test_something(mock_submagic_api_responses):
            languages = mock_submagic_api_responses["list_languages"]
            assert len(languages) > 100
    """
    return {
        "list_languages": {
            "languages": [
                {"code": "en", "name": "English"},
                {"code": "es", "name": "Spanish"},
                # ... would have 107+ languages
            ]
        },
        "list_templates": {
            "templates": [
                {"id": "hormozi", "name": "Hormozi"},
                {"id": "sara", "name": "Sara"},
                # ... would have 30+ templates
            ]
        },
        "create_project": {
            "project_id": "test_project_123",
            "status": "pending",
            "message": "Project created successfully"
        },
        "get_project": {
            "project_id": "test_project_123",
            "status": "completed",
            "progress": 100,
            "download_url": "https://example.com/video.mp4"
        }
    }


# ==========================================
# Pytest Hooks
# ==========================================

def pytest_configure(config):
    """
    Pytest configuration hook - runs before test collection.
    
    This is where we can add custom configuration, markers, etc.
    """
    # Add custom markers programmatically (in addition to pytest.ini)
    config.addinivalue_line(
        "markers",
        "slow: marks tests as slow (deselect with '-m \"not slow\"')"
    )


def pytest_collection_modifyitems(config, items):
    """
    Pytest hook to modify collected test items.
    
    This can be used to:
    - Add markers based on test names
    - Skip tests based on conditions
    - Reorder tests
    """
    # Example: Mark all tests in tests/e2e/ as e2e automatically
    for item in items:
        if "e2e" in str(item.fspath):
            item.add_marker(pytest.mark.e2e)

