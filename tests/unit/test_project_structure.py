"""
Unit tests for project structure validation

These tests verify that the project structure matches the architecture
specification and that all required files are present.

Test Coverage:
- Test 1.1.1 (P2): Project structure created correctly
- Test 1.1.2 (P3): Python version compatibility
"""

import os
import sys
import pytest
from pathlib import Path


# Helper to get project root directory
PROJECT_ROOT = Path(__file__).parent.parent.parent


@pytest.mark.unit
@pytest.mark.p2
@pytest.mark.epic1
@pytest.mark.story1_1
def test_project_structure_exists():
    """
    Test 1.1.1: Verify project structure created correctly
    
    Validates that all required directories exist according to the
    architecture specification in docs/architecture.md.
    
    Expected structure:
    - src/submagic_composio/
    - src/submagic_composio/client/
    - src/submagic_composio/models/
    - src/submagic_composio/tools/
    """
    # Check main package directory
    submagic_composio_dir = PROJECT_ROOT / "src" / "submagic_composio"
    assert submagic_composio_dir.exists(), "src/submagic_composio/ directory must exist"
    assert submagic_composio_dir.is_dir(), "src/submagic_composio/ must be a directory"
    
    # Check subdirectories
    required_subdirs = ["client", "models", "tools"]
    for subdir in required_subdirs:
        subdir_path = submagic_composio_dir / subdir
        assert subdir_path.exists(), f"src/submagic_composio/{subdir}/ must exist"
        assert subdir_path.is_dir(), f"src/submagic_composio/{subdir}/ must be a directory"
        
        # Check __init__.py exists in each subdirectory (makes it a Python package)
        init_file = subdir_path / "__init__.py"
        assert init_file.exists(), f"src/submagic_composio/{subdir}/__init__.py must exist"


@pytest.mark.unit
@pytest.mark.p2
@pytest.mark.epic1
@pytest.mark.story1_1
def test_required_files_exist():
    """
    Verify that all required project files exist.
    
    Required files:
    - pyproject.toml (project metadata and dependencies)
    - requirements.txt (pip dependencies)
    - Dockerfile (containerization)
    - railway.json (deployment configuration)
    - pytest.ini (test configuration)
    - .env.example (environment variable template)
    """
    required_files = [
        "pyproject.toml",
        "requirements.txt",
        "Dockerfile",
        "railway.json",
        "pytest.ini",
        ".env.example"
    ]
    
    for filename in required_files:
        file_path = PROJECT_ROOT / filename
        assert file_path.exists(), f"{filename} must exist in project root"
        assert file_path.is_file(), f"{filename} must be a file"


@pytest.mark.unit
@pytest.mark.p2
@pytest.mark.epic1
@pytest.mark.story1_1
def test_dependencies_declared_in_pyproject():
    """
    Verify that critical dependencies are declared in pyproject.toml.
    
    Required dependencies:
    - composio-core (for Composio SDK integration)
    - httpx (for HTTP client)
    - pydantic (for input validation)
    - python-dotenv (for environment variable management)
    """
    pyproject_path = PROJECT_ROOT / "pyproject.toml"
    with open(pyproject_path, 'r') as f:
        content = f.read()
    
    # Check for required dependencies
    required_deps = [
        "composio-core",
        "httpx",
        "pydantic",
        "python-dotenv"
    ]
    
    for dep in required_deps:
        assert dep in content, f"{dep} must be declared in pyproject.toml dependencies"


@pytest.mark.unit
@pytest.mark.p2
@pytest.mark.epic1
@pytest.mark.story1_1
def test_dependencies_declared_in_requirements():
    """
    Verify that critical dependencies are declared in requirements.txt.
    
    This redundant check ensures pip installations work correctly
    even if pyproject.toml is not used.
    """
    requirements_path = PROJECT_ROOT / "requirements.txt"
    with open(requirements_path, 'r') as f:
        content = f.read()
    
    # Check for required dependencies
    required_deps = [
        "composio-core",
        "httpx",
        "pydantic",
        "pytest"
    ]
    
    for dep in required_deps:
        assert dep in content, f"{dep} must be declared in requirements.txt"


@pytest.mark.unit
@pytest.mark.p3
@pytest.mark.epic1
@pytest.mark.story1_1
def test_python_version_compatibility():
    """
    Test 1.1.2 (P3): Verify Python version compatibility
    
    From PRD/Architecture: Python 3.8+ required
    From pyproject.toml: requires-python = ">=3.8"
    
    This test validates that the current Python interpreter
    meets the minimum version requirement.
    """
    # Get current Python version
    current_version = sys.version_info
    
    # Minimum required version: Python 3.8
    min_major = 3
    min_minor = 8
    
    assert current_version.major >= min_major, \
        f"Python {min_major}.{min_minor}+ required, but running Python {current_version.major}.{current_version.minor}"
    
    if current_version.major == min_major:
        assert current_version.minor >= min_minor, \
            f"Python {min_major}.{min_minor}+ required, but running Python {current_version.major}.{current_version.minor}"


@pytest.mark.unit
@pytest.mark.p2
@pytest.mark.epic1
@pytest.mark.story1_1
def test_docker_configuration():
    """
    Verify Dockerfile exists and has correct configuration.
    
    Validates:
    - Dockerfile uses correct base image (python:3.10-slim)
    - Dockerfile has correct CMD
    - Dockerfile includes health check
    """
    dockerfile_path = PROJECT_ROOT / "Dockerfile"
    with open(dockerfile_path, 'r') as f:
        content = f.read()
    
    # Check base image
    assert "FROM python:3.10-slim" in content, "Dockerfile must use python:3.10-slim base image"
    
    # Check CMD (corrected path from test review)
    assert 'CMD ["python", "src/submagic_composio/app.py"]' in content, \
        "Dockerfile CMD must use correct path: python src/submagic_composio/app.py"
    
    # Check health check exists
    assert "HEALTHCHECK" in content, "Dockerfile must include health check"


@pytest.mark.unit
@pytest.mark.p2
@pytest.mark.epic1
@pytest.mark.story1_1
def test_railway_configuration():
    """
    Verify railway.json has correct configuration.
    
    Validates:
    - Correct start command (matches Dockerfile CMD)
    - Restart policy configured
    - Docker builder specified
    """
    import json
    
    railway_path = PROJECT_ROOT / "railway.json"
    with open(railway_path, 'r') as f:
        config = json.load(f)
    
    # Check build configuration
    assert "build" in config, "railway.json must have build configuration"
    assert config["build"]["builder"] == "DOCKERFILE", "Must use Dockerfile builder"
    
    # Check deploy configuration
    assert "deploy" in config, "railway.json must have deploy configuration"
    assert config["deploy"]["startCommand"] == "python src/submagic_composio/app.py", \
        "Railway startCommand must match Dockerfile CMD"
    
    # Check restart policy
    assert config["deploy"]["restartPolicyType"] == "ON_FAILURE", \
        "Must have restart policy configured"


@pytest.mark.unit
@pytest.mark.p2
@pytest.mark.epic1
@pytest.mark.story1_2
def test_app_entry_point_exists():
    """
    Verify that app.py exists and is executable.
    
    This is the main entry point for the Composio integration.
    From Story 1.2 acceptance criteria.
    """
    app_path = PROJECT_ROOT / "src" / "submagic_composio" / "app.py"
    assert app_path.exists(), "src/submagic_composio/app.py must exist"
    assert app_path.is_file(), "app.py must be a file"
    
    # Check that file is not empty
    assert app_path.stat().st_size > 0, "app.py must not be empty"

