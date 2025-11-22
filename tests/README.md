# Test Framework Setup

This document explains the test infrastructure for the Submagic MCP Server - Composio Integration project.

## 🧪 Test Structure

```
tests/
├── __init__.py              # Test package initialization
├── conftest.py              # Shared fixtures and pytest configuration
├── unit/                    # Unit tests (fast, isolated)
│   ├── __init__.py
│   └── test_project_structure.py
├── integration/             # Integration tests (API, SDK interaction)
│   └── __init__.py
└── e2e/                     # End-to-end tests (full workflows)
    └── __init__.py
```

## 📋 Test Configuration

### pytest.ini
Configures pytest behavior:
- Test discovery patterns
- Test markers (p0, p1, p2, p3, unit, integration, e2e)
- Command line options
- Async test support

### conftest.py
Shared fixtures:
- `project_root` - Path to project root
- `mock_env_vars` - Mock environment variables for tests
- `mock_composio_client` - Mock Composio SDK client
- `mock_submagic_api_responses` - Mock API responses

## 🚀 Running Tests

### Install Test Dependencies

```bash
# Install all dependencies including test frameworks
pip install -r requirements.txt
```

### Run All Tests

```bash
pytest
```

### Run Tests by Priority

```bash
# P0 tests only (critical, must pass)
pytest -m p0

# P0 + P1 tests (important features)
pytest -m "p0 or p1"

# P2 + P3 tests (secondary features)
pytest -m "p2 or p3"
```

### Run Tests by Level

```bash
# Unit tests only (fast, isolated)
pytest -m unit

# Integration tests only
pytest -m integration

# E2E tests only
pytest -m e2e
```

### Run Tests by Epic/Story

```bash
# All Epic 1 tests
pytest -m epic1

# Story 1.1 tests only
pytest -m story1_1

# Story 1.2 tests only
pytest -m story1_2
```

### Run Tests by Risk Category

```bash
# Security tests
pytest -m risk_sec

# Performance tests
pytest -m risk_perf
```

### Run with Verbose Output

```bash
pytest -v
```

### Run with Coverage (if pytest-cov installed)

```bash
pytest --cov=src/submagic_composio --cov-report=term-missing
```

## 🎯 Test Markers

From `pytest.ini`, tests can be marked with:

### Priority Levels (from test-design-system.md)
- `@pytest.mark.p0` - Critical (must pass, blocks release)
- `@pytest.mark.p1` - High (important features)
- `@pytest.mark.p2` - Medium (secondary features)
- `@pytest.mark.p3` - Low (nice-to-have)

### Test Levels
- `@pytest.mark.unit` - Unit tests (fast, isolated)
- `@pytest.mark.integration` - Integration tests (API calls)
- `@pytest.mark.e2e` - End-to-end tests (full workflows)

### Epic/Story Tags
- `@pytest.mark.epic1` - Epic 1: Foundation & Composio Integration
- `@pytest.mark.epic2` - Epic 2: Submagic Tool Implementation
- `@pytest.mark.epic3` - Epic 3: Authentication & Deployment
- `@pytest.mark.story1_1` - Story 1.1: Project Initialization
- `@pytest.mark.story1_2` - Story 1.2: Core Application Entry Point
- ... (and more)

### Risk Categories
- `@pytest.mark.risk_tech` - Technical risk
- `@pytest.mark.risk_sec` - Security risk
- `@pytest.mark.risk_perf` - Performance risk
- `@pytest.mark.risk_data` - Data integrity risk
- `@pytest.mark.risk_bus` - Business impact risk
- `@pytest.mark.risk_ops` - Operations risk

### Feature Categories
- `@pytest.mark.smoke` - Smoke tests (<5 min)
- `@pytest.mark.feature_parity` - Feature parity tests
- `@pytest.mark.validation` - Input validation tests
- `@pytest.mark.error_handling` - Error handling tests
- `@pytest.mark.auth` - Authentication tests
- `@pytest.mark.deployment` - Deployment validation tests

## 📝 Writing Tests

### Example Test

```python
import pytest

@pytest.mark.unit
@pytest.mark.p1
@pytest.mark.epic1
@pytest.mark.story1_2
def test_example(mock_env_vars):
    """
    Test example with proper markers.
    
    This test is:
    - Unit level (isolated, no external dependencies)
    - P1 priority (important feature)
    - Part of Epic 1, Story 1.2
    """
    from submagic_composio.app import get_composio_api_key
    
    # Test uses mock_env_vars fixture
    api_key = get_composio_api_key()
    assert api_key == mock_env_vars["COMPOSIO_API_KEY"]
```

### Async Tests

```python
import pytest

@pytest.mark.asyncio
@pytest.mark.unit
@pytest.mark.p0
async def test_async_example():
    """
    Async tests are supported via pytest-asyncio.
    
    Note: @pytest.mark.asyncio is required for async tests.
    """
    result = await some_async_function()
    assert result == expected_value
```

## 🔍 Current Test Coverage

### Story 1.1: Project Initialization & Dependencies

**Tests Implemented:**
- ✅ `test_project_structure_exists` (P2) - Verifies directory structure
- ✅ `test_required_files_exist` (P2) - Verifies all required files present
- ✅ `test_dependencies_declared_in_pyproject` (P2) - Checks pyproject.toml
- ✅ `test_dependencies_declared_in_requirements` (P2) - Checks requirements.txt
- ✅ `test_python_version_compatibility` (P3) - Validates Python 3.8+
- ✅ `test_docker_configuration` (P2) - Validates Dockerfile
- ✅ `test_railway_configuration` (P2) - Validates railway.json
- ✅ `test_app_entry_point_exists` (P2) - Verifies app.py exists

**Status:** ✅ Story 1.1 fully testable

### Story 1.2: Core Application Entry Point

**Tests Ready to Implement:**
- Test 1.2.1 (P0) - Server starts and stays running
- Test 1.2.2 (P1) - Missing env var error handling

These tests require the app.py to be more complete (currently a stub).

## 🏃 Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Story 1.1 tests:**
   ```bash
   pytest tests/unit/test_project_structure.py -v
   ```

3. **Expected output:**
   ```
   tests/unit/test_project_structure.py::test_project_structure_exists PASSED
   tests/unit/test_project_structure.py::test_required_files_exist PASSED
   tests/unit/test_project_structure.py::test_dependencies_declared_in_pyproject PASSED
   tests/unit/test_project_structure.py::test_dependencies_declared_in_requirements PASSED
   tests/unit/test_project_structure.py::test_python_version_compatibility PASSED
   tests/unit/test_project_structure.py::test_docker_configuration PASSED
   tests/unit/test_project_structure.py::test_railway_configuration PASSED
   tests/unit/test_project_structure.py::test_app_entry_point_exists PASSED
   
   ========== 8 passed in 0.12s ==========
   ```

## 📚 Next Steps

1. **Complete Story 1.2** - Implement full app.py functionality
2. **Add Story 1.2 tests** - Test server startup and error handling
3. **Complete Story 1.3** - Implement shared utilities
4. **Add Story 1.3 tests** - Test SubmagicClient and utility functions
5. **Run P0 smoke tests** - Verify critical paths work

## 🔗 Related Documents

- [Test Design System](../docs/test-design-system.md) - Complete test strategy (53 tests, 6.5 days effort)
- [PRD](../docs/prd.md) - Product requirements (63 functional requirements)
- [Architecture](../docs/architecture.md) - Technical architecture (Composio integration pattern)
- [Epics](../docs/epics.md) - Epic and story breakdown (3 epics, 9 stories)

