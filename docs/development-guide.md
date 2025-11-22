# Development Guide - Submagic MCP Server

## Overview

This guide covers local development setup, testing, building, and contributing to the Submagic MCP Server project.

**Target Audience:** Developers who want to modify, extend, or contribute to the server

---

## Prerequisites

### Required Software

| Software | Minimum Version | Purpose | Installation |
|----------|----------------|---------|--------------|
| **Python** | 3.8+ | Runtime environment | https://python.org/downloads |
| **pip** | 20.0+ | Package manager | Included with Python |
| **git** | 2.0+ | Version control | https://git-scm.com |

### Optional Tools

| Tool | Purpose | Installation |
|------|---------|--------------|
| **virtualenv** | Environment isolation | `pip install virtualenv` |
| **twine** | PyPI publishing | `pip install twine` |
| **build** | Package building | `pip install build` |

---

## Getting Started

### 1. Clone Repository

```bash
# Clone the repository
git clone https://github.com/sidart10/submagic-mcp-server.git

# Navigate to project directory
cd submagic-mcp-server
```

### 2. Create Virtual Environment

**Why?** Isolates project dependencies from system Python

**Linux/macOS:**
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

**Windows:**
```cmd
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate
```

**Verification:**
```bash
# Should show virtual environment path
which python

# Should show Python 3.8+
python --version
```

### 3. Install Dependencies

**Option A: From requirements.txt** (Recommended for development)
```bash
pip install -r requirements.txt
```

**Option B: Editable Install** (Links to source code)
```bash
pip install -e .
```

**Verify Installation:**
```bash
# Should list: mcp, httpx, pydantic, python-dotenv
pip list
```

---

## Configuration

### 1. Get Submagic API Key

1. Visit https://app.submagic.co/signup
2. Create account or sign in
3. Navigate to Settings → API Keys
4. Generate new API key (starts with `sk-`)
5. Copy the key (shown only once!)

### 2. Configure Environment

**Option A: .env File** (Recommended for development)

Create `.env` file in project root:
```bash
# .env
SUBMAGIC_API_KEY=sk-your-api-key-here
```

**Security Note:** `.env` is in `.gitignore` - will NOT be committed

**Option B: Shell Export**
```bash
export SUBMAGIC_API_KEY="sk-your-api-key-here"
```

**Option C: IDE Configuration**

**VS Code** (`.vscode/launch.json`):
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python: Submagic MCP",
      "type": "python",
      "request": "launch",
      "module": "submagic_mcp",
      "env": {
        "SUBMAGIC_API_KEY": "sk-your-key-here"
      }
    }
  ]
}
```

---

## Development Workflow

### Project Structure

```
submagic-mcp-server/
├── src/submagic_mcp/
│   └── __init__.py          # 🔧 Main development file (1,114 lines)
├── tests/
│   └── test_server.py       # ✅ Test suite
├── docs/                    # 📚 Documentation
├── pyproject.toml           # ⚙️ Package configuration
└── requirements.txt         # 📦 Dependencies
```

**Primary File:** `src/submagic_mcp/__init__.py`

All tool implementations, models, and logic are in this single file.

### Code Organization in __init__.py

**Lines 1-23:** Imports and FastMCP initialization
```python
import os, asyncio, httpx
from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel, Field

app = FastMCP("submagic_mcp")
```

**Lines 29-191:** Pydantic Models (Input Validation)
```python
class CreateProjectInput(BaseModel):
    # Validation rules for create_project tool

class GetProjectInput(BaseModel):
    # Validation rules for get_project tool

# ... 3 more models
```

**Lines 197-295:** API Helper Functions
```python
def get_api_key() -> str:
    # Retrieves API key from environment

async def make_api_request(...):
    # Makes HTTP request to Submagic API

def truncate_text(...):
    # Truncates responses to 25,000 chars

def format_project_response(...):
    # Formats project data as Markdown
```

**Lines 369-1100:** MCP Tool Implementations (7 tools)
```python
@app.tool()
async def submagic_list_languages() -> List[TextContent]:
    # Implementation

@app.tool()
async def submagic_create_project(...) -> List[TextContent]:
    # Implementation

# ... 5 more tools
```

**Lines 1107-1113:** Entry Point
```python
def main():
    app.run()

if __name__ == "__main__":
    main()
```

---

## Running the Server

### Method 1: Module Invocation (Recommended)

```bash
python -m submagic_mcp
```

**Use Case:** Development testing, debugging

### Method 2: CLI Command (After Install)

```bash
# Only works after: pip install -e .
submagic-mcp
```

**Use Case:** Testing installed package behavior

### Method 3: Direct Execution

```bash
python src/submagic_mcp/__init__.py
```

**Use Case:** Quick testing without installation

### Expected Output

```
Server listening on stdio...
```

**Note:** Server waits for MCP protocol messages on stdin. Won't output anything until messages received.

---

## Testing

### Run Test Suite

```bash
# From project root with venv activated
python tests/test_server.py
```

### Expected Output (Success)

```
============================================================
SUBMAGIC MCP SERVER TEST
============================================================

1. Checking API key...
   API key loaded: sk-abc1234...

2. Listing available tools...
   Found 7 tools:
   - submagic_list_languages
   - submagic_list_templates
   - submagic_create_project
   - submagic_get_project
   - submagic_update_project
   - submagic_export_project
   - submagic_create_magic_clips

3. Testing API call: list_languages...
   SUCCESS: Languages retrieved

4. Testing API call: list_templates...
   SUCCESS: Templates retrieved

============================================================
ALL TESTS PASSED!
============================================================

The MCP server is properly configured and ready to use.
You can now add it to your Claude Desktop config.
```

### Test Failures

**Missing API Key:**
```
ERROR: SUBMAGIC_API_KEY environment variable is required.
```

**Solution:** Configure environment variable (see Configuration section)

**Invalid API Key:**
```
ERROR: Authentication failed
```

**Solution:** Verify API key at https://app.submagic.co

**Network Issues:**
```
ERROR: Request timeout / Connection failed
```

**Solution:** Check internet connection, firewall settings

---

## Adding a New Tool

### Step-by-Step Guide

**1. Define Pydantic Model (if inputs required)**

Add to lines ~30-190:

```python
class MyNewToolInput(BaseModel):
    """Input model for my_new_tool"""
    param1: str = Field(
        ...,
        min_length=1,
        description="Description of param1"
    )
    param2: Optional[int] = Field(
        None,
        ge=0,
        le=100,
        description="Optional parameter (0-100)"
    )
```

**2. Implement Tool Function**

Add at end of tools section (~line 1100):

```python
@app.tool()
async def submagic_my_new_tool(
    param1: str,
    param2: Optional[int] = None
) -> List[TextContent]:
    """
    Description of what this tool does.
    
    This docstring becomes the tool's description in MCP protocol.
    Use clear, concise language explaining purpose and usage.
    
    Args:
        param1: Description of param1
        param2: Description of param2 (default: None)
    
    Returns:
        Formatted response for LLM consumption
        
    Rate Limit: X requests/hour
    
    Example:
        submagic_my_new_tool("example", 50)
    """
    # 1. Validate inputs
    try:
        input_data = MyNewToolInput(param1=param1, param2=param2)
    except Exception as e:
        return [TextContent(
            type="text",
            text=f"Input validation error: {str(e)}"
        )]
    
    # 2. Make API request
    result = await make_api_request(
        "POST",
        "endpoint/path",
        data={"param1": input_data.param1, "param2": input_data.param2}
    )
    
    # 3. Handle errors
    if "error" in result:
        return [TextContent(
            type="text",
            text=f"Error: {result['error']}\n{result['message']}"
        )]
    
    # 4. Format response
    output = f"""# Result
    
**Success!**

Details: {result.get('details', 'N/A')}
"""
    
    # 5. Return
    return [TextContent(type="text", text=truncate_text(output))]
```

**3. Add Test**

Add to `tests/test_server.py`:

```python
# Test X: Call my_new_tool
print("\nX. Testing API call: my_new_tool...")
try:
    result = await app.call_tool('submagic_my_new_tool', {
        'param1': 'test_value',
        'param2': 42
    })
    if 'Success' in str(result):
        print("   SUCCESS: my_new_tool works")
    else:
        print("   WARNING: Unexpected response format")
except Exception as e:
    print(f"   ERROR: {e}")
    sys.exit(1)
```

**4. Update Documentation**

- Add tool to `docs/api-contracts.md`
- Update README.md with usage example
- Update tool count in documentation (currently 7 → 8)

**5. Test & Commit**

```bash
# Run tests
python tests/test_server.py

# Verify tool shows up
python -m submagic_mcp  # Then check logs for tool registration

# Commit changes
git add src/submagic_mcp/__init__.py tests/test_server.py
git commit -m "Add submagic_my_new_tool"
```

---

## Building & Packaging

### Build Package

```bash
# Install build tool
pip install build

# Build wheel and source distribution
python -m build

# Output in dist/
# - submagic_mcp_server-X.X.X-py3-none-any.whl
# - submagic_mcp_server-X.X.X.tar.gz
```

### Verify Package

```bash
# Check package contents
python -m zipfile -l dist/submagic_mcp_server-*.whl

# Test install in clean environment
python -m venv test_venv
source test_venv/bin/activate
pip install dist/submagic_mcp_server-*.whl
submagic-mcp --version  # Verify CLI works
deactivate
rm -rf test_venv
```

### Publish to PyPI (Maintainers Only)

```bash
# Install twine
pip install twine

# Upload to TestPyPI first
twine upload --repository testpypi dist/*

# Verify on https://test.pypi.org/project/submagic-mcp-server/

# Upload to production PyPI
twine upload dist/*
```

**Note:** Requires PyPI account and API token

---

## Code Style & Standards

### Python Style Guide

**Follow:** PEP 8 (Python Enhancement Proposal 8)

**Key Rules:**
- Indentation: 4 spaces (no tabs)
- Line length: 88 characters (Black formatter default)
- Docstrings: Google style
- Type hints: Use throughout

### Type Hints

**Always use type hints:**
```python
def get_api_key() -> str:
    # ...

async def make_api_request(
    method: str,
    endpoint: str,
    data: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    # ...
```

### Docstrings

**Function docstrings:**
```python
def truncate_text(text: str, max_length: int = CHARACTER_LIMIT) -> str:
    """
    Truncate text to maximum length with ellipsis
    
    Args:
        text: Text to truncate
        max_length: Maximum allowed length (default: 25000)
        
    Returns:
        Truncated text with "..." if exceeded, original otherwise
    """
```

**Tool docstrings:**
```python
@app.tool()
async def submagic_list_languages() -> List[TextContent]:
    """
    Get list of supported languages for transcription and captions.
    
    Returns comprehensive list of 100+ language codes that can be used
    when creating projects. Useful for determining which language code
    to use for your video content.
    
    Returns:
        List of language codes with names (e.g., "en - English")
        
    Rate Limit: 1000 requests/hour
    """
```

### Async/Await Best Practices

**All tools must be async:**
```python
@app.tool()
async def my_tool() -> List[TextContent]:  # ✅ async
    result = await make_api_request(...)    # ✅ await
    return [TextContent(...)]
```

**Use httpx.AsyncClient:**
```python
async with httpx.AsyncClient(timeout=120.0) as client:
    response = await client.request(...)
```

---

## Debugging

### Enable Debug Logging

```python
# Add at top of __init__.py
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Print Debugging

```python
@app.tool()
async def submagic_create_project(...):
    print(f"[DEBUG] Creating project: {title}")  # Logs to stderr
    # ...
```

### IDE Debugging

**VS Code:**
1. Set breakpoints in `__init__.py`
2. Press F5 to start debugging
3. Server runs in debug mode
4. Send MCP messages to trigger breakpoints

**PyCharm:**
1. Right-click `__init__.py`
2. "Debug 'submagic_mcp'"
3. Set breakpoints as needed

### Common Issues

**Issue:** "Module not found: submagic_mcp"

**Solution:**
```bash
# Install in editable mode
pip install -e .

# Or run directly
python -m submagic_mcp
```

---

**Issue:** "SUBMAGIC_API_KEY not found"

**Solution:**
- Check `.env` file exists
- Verify environment variable: `echo $SUBMAGIC_API_KEY`
- Restart terminal/IDE after setting

---

**Issue:** "httpx.TimeoutException"

**Solution:**
- Increase timeout in `make_api_request()` (currently 120s)
- Check internet connection
- Verify Submagic API status

---

## Version Management

### Updating Version

**Edit pyproject.toml:**
```toml
[project]
version = "1.2.0"  # Increment version
```

**Edit server.json:**
```json
{
  "version": "1.2.0",
  "packages": [{
    "version": "1.2.0"
  }]
}
```

**Semantic Versioning (semver):**
- **Major (X.0.0):** Breaking changes
- **Minor (1.X.0):** New features, backward compatible
- **Patch (1.1.X):** Bug fixes

**Commit & Tag:**
```bash
git add pyproject.toml server.json
git commit -m "Bump version to 1.2.0"
git tag v1.2.0
git push origin main --tags
```

---

## Contributing

### Contribution Workflow

1. **Fork Repository**
   - Visit https://github.com/sidart10/submagic-mcp-server
   - Click "Fork" button

2. **Clone Your Fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/submagic-mcp-server.git
   cd submagic-mcp-server
   ```

3. **Create Feature Branch**
   ```bash
   git checkout -b feature/my-awesome-feature
   ```

4. **Make Changes**
   - Edit code
   - Add tests
   - Update documentation

5. **Test Thoroughly**
   ```bash
   python tests/test_server.py
   ```

6. **Commit Changes**
   ```bash
   git add .
   git commit -m "Add awesome feature"
   ```

7. **Push to Fork**
   ```bash
   git push origin feature/my-awesome-feature
   ```

8. **Open Pull Request**
   - Visit original repo
   - Click "New Pull Request"
   - Select your fork and branch
   - Describe changes clearly

### Pull Request Guidelines

**✅ Good PRs:**
- Single focused change
- Tests included
- Documentation updated
- Clear commit messages
- Passes existing tests

**❌ Avoid:**
- Multiple unrelated changes
- No tests
- Breaking changes without discussion
- Large refactors without approval

---

## Dependencies

### Core Dependencies

```
mcp>=1.0.0               # Model Context Protocol SDK
httpx>=0.27.0            # Async HTTP client
pydantic>=2.0.0          # Input validation
python-dotenv>=1.0.0     # .env file support
```

### Development Dependencies

```
build                    # Package building
twine                    # PyPI publishing
```

### Updating Dependencies

```bash
# Update all to latest compatible versions
pip install --upgrade mcp httpx pydantic python-dotenv

# Update requirements.txt
pip freeze > requirements.txt

# Test after updates
python tests/test_server.py
```

**Caution:** Test thoroughly after major version upgrades (especially Pydantic v2 → v3)

---

## IDE Setup

### VS Code

**Recommended Extensions:**
- Python (ms-python.python)
- Pylance (ms-python.vscode-pylance)
- Python Docstring Generator
- GitLens

**Settings (.vscode/settings.json):**
```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/venv/bin/python",
  "python.formatting.provider": "black",
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": true,
  "editor.formatOnSave": true
}
```

### PyCharm

**Project Interpreter:**
1. File → Settings → Project → Python Interpreter
2. Add Interpreter → Existing Environment
3. Select `venv/bin/python`

**Run Configuration:**
1. Run → Edit Configurations
2. Add New → Python
3. Module name: `submagic_mcp`
4. Environment variables: `SUBMAGIC_API_KEY=...`

---

## Resources

### Documentation
- **Project README:** [README.md](../README.md)
- **API Contracts:** [api-contracts.md](./api-contracts.md)
- **Security Guide:** [configuration-security.md](./configuration-security.md)
- **Source Tree:** [source-tree-analysis.md](./source-tree-analysis.md)

### External Resources
- **Submagic API Docs:** https://docs.submagic.co
- **MCP Protocol:** https://modelcontextprotocol.io
- **FastMCP SDK:** https://github.com/jlowin/fastmcp
- **httpx Docs:** https://www.python-httpx.org
- **Pydantic Docs:** https://docs.pydantic.dev

### Community
- **GitHub Issues:** https://github.com/sidart10/submagic-mcp-server/issues
- **GitHub Discussions:** https://github.com/sidart10/submagic-mcp-server/discussions

---

## Quick Reference

### Common Commands

```bash
# Setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run
python -m submagic_mcp

# Test
python tests/test_server.py

# Build
python -m build

# Clean
rm -rf dist/ build/ *.egg-info/
```

### File Paths

```
Main source:    src/submagic_mcp/__init__.py
Tests:          tests/test_server.py
Config:         pyproject.toml
Dependencies:   requirements.txt
MCP Registry:   server.json
```

---

**Last Updated:** 2025-11-21

**Version:** 1.1.0

**Maintainer:** Sid Dani (sidart10@github.com)

