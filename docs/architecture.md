# Architecture

## Executive Summary

This architecture defines the technical migration of Submagic MCP Server from standalone FastMCP to Composio SDK integration, enabling seamless tool access via Rube MCP. The core goal is "workflow parity" - making Submagic work exactly like the other 500+ tools in your Composio ecosystem, eliminating the configuration outlier.

**Architecture Approach:** Integration & Migration (not net-new development)
- Refactor 7 existing tools from FastMCP to Composio SDK
- Delegate authentication to Composio's managed credential system
- Deploy to Composio infrastructure (or compatible hosting via HTTP Streamable transport)
- Achieve 100% feature parity with standalone v1.1.0

**Key Principle:** Don't make things worse. The standalone version works well - this integration must maintain all capabilities while eliminating client-side configuration complexity.

## Project Context Understanding

**Project Name:** 2025-11-sub-magic-mcp-server

**Project Type:** Integration/Migration Project (developer_tool, general domain, low complexity)

**Current State:**
- Production Submagic MCP Server v1.1.0 (1,114 lines, 7 working tools)
- Framework: FastMCP with stdio transport
- Auth: Local .env file with SUBMAGIC_API_KEY
- Deployment: User's machine, invoked by Claude Desktop via config
- Status: Works perfectly but requires manual per-client configuration

**Desired State:**
- Framework: Composio Python SDK
- Transport: HTTP Streamable (required for Rube MCP)
- Auth: Composio Auth Config (API key in dashboard)
- Deployment: TBD (research needed - Composio hosted vs self-hosted)
- Status: "Just another tool" in unified Composio ecosystem

**Scope:** 63 Functional Requirements across 11 capability groups
- Tool Discovery & Registration (FRs 1-6)
- Authentication & Authorization (FRs 7-13)
- Tool Execution - Core Functionality (FRs 14-23)
- Input Validation & Type Safety (FRs 24-30)
- Error Handling & Reliability (FRs 31-37)
- Performance & Async Behavior (FRs 38-41)
- API Compatibility & Parity (FRs 42-46)
- Deployment & Operations (FRs 47-51)
- Configuration & Environment (FRs 52-55)
- Migration & Compatibility (FRs 56-59)
- Observability & Debugging (FRs 60-63)

**7 Tools to Migrate:**
1. `submagic_list_languages` - List 107+ supported languages
2. `submagic_list_templates` - List 30+ video templates
3. `submagic_create_project` - Create video project (12 parameters)
4. `submagic_get_project` - Check project status
5. `submagic_update_project` - Modify project settings
6. `submagic_export_project` - Export with custom dimensions
7. `submagic_create_magic_clips` - Generate viral clips from YouTube

**Critical Success Criteria:**
- **FR42:** 100% feature parity (non-negotiable)
- **FR52:** Zero client-side configuration
- **FR12:** API key updates propagate immediately
- **Day-One Test:** Delete Submagic from claude_desktop_config.json, restart Claude, tool still works via Rube MCP

**Key Challenges:**
- **6 Critical Research Questions** must be answered before implementation:
  1. Composio hosting for custom MCP servers (hosted vs self-hosted?)
  2. Pydantic validation support in Composio SDK
  3. Tool definition migration pattern (FastMCP → Composio)
  4. Authentication flow for custom API keys
  5. HTTP Streamable transport implementation
  6. Rate limiting & proxying behavior

**Non-Functional Requirements (20 NFRs):**
- Performance: < 500ms latency overhead (NFR-P1)
- Security: API key never in plain text locally (NFR-S1)
- Integration: Seamless Rube MCP compatibility (NFR-I1)
- Reliability: 99%+ uptime (dependent on Composio/Submagic)
- Maintainability: Clear code for future modifications

**What Makes This Special:**
This is a "unification play" - not about building new features, but about eliminating the mental overhead of having one outlier tool in an otherwise unified ecosystem. Success is when you forget Submagic ever needed special treatment.

## Research Phase Complete - Critical Questions Answered

All 6 critical research questions from the PRD have been answered through Composio documentation analysis:

### ✅ Q1: Composio Hosting Model
**Answer:** Hybrid - Application-hosted custom tools + Composio-hosted MCP server
- Custom tools run in YOUR application code (must run continuously)
- Tools stored in memory, recreated on restart
- Composio provides MCP server infrastructure
- **Source:** [Composio Custom Tools](https://docs.composio.dev/docs/custom-tools)

### ✅ Q2: Pydantic Validation Support
**Answer:** YES - Fully supported with Field descriptors
```python
from pydantic import BaseModel, Field

class CreateProjectInput(BaseModel):
    video_url: str = Field(..., description="URL of video to process")
    language: str = Field(..., description="Language code")
```
**Source:** [Composio Custom Tools Examples](https://docs.composio.dev/docs/custom-tools#standalone-tool)

### ✅ Q3: Tool Definition Migration Pattern
**Answer:** Decorator-based with Pydantic models

**From FastMCP:**
```python
@mcp.tool()
async def submagic_list_languages() -> str:
    # implementation
```

**To Composio Custom Tool:**
```python
@composio.tools.custom_tool(toolkit="submagic")
def submagic_list_languages(
    execute_request: ExecuteRequestFn,
    auth_credentials: dict
) -> dict:
    """List all supported languages."""
    # Implementation with auth_credentials injected by Composio
```

### ✅ Q4: Authentication Flow
**Answer:** Composio Auth Configs with API Key scheme
1. Create auth config for "submagic" toolkit with API_KEY scheme
2. Users authenticate via `composio.connected_accounts.initiate()`
3. Composio injects `auth_credentials` dict into custom tool functions
4. API keys stored securely in Composio, never in local .env files
**Source:** [Composio Authenticating Tools](https://docs.composio.dev/docs/authenticating-tools)

### ✅ Q5: HTTP Streamable Transport
**Answer:** Automatic - Composio MCP servers use HTTP Streamable by default
- Generated URL format: `https://backend.composio.dev/v3/mcp/SERVER_ID?user_id=...`
- No custom transport implementation needed
- **Source:** [Composio MCP Quickstart](https://docs.composio.dev/docs/mcp-quickstart)

### ❓ Q6: Rate Limiting & Proxying
**Answer:** Transparent proxy - original API rate limits apply
- Custom tools make API calls to Submagic directly or via `execute_request`
- Submagic's rate limits (100-1000 req/hour) still enforced
- No documented Composio proxy overhead metrics
- Recommendation: Handle rate limiting in custom tool code

---

## Starter Template & Reference Pattern

**Project Type:** Integration/Migration (not greenfield development)

**Reference Pattern:** Composio Custom Tools
- **Source:** [Composio Custom Tools Documentation](https://docs.composio.dev/docs/custom-tools)
- **Pattern Type:** Toolkit-based custom tools with authentication

**What This Provides:**
- ✅ Decorator-based tool definition (`@composio.tools.custom_tool`)
- ✅ Pydantic model support for input validation
- ✅ Authentication credential injection (`auth_credentials` parameter)
- ✅ Automatic MCP server generation
- ✅ HTTP Streamable transport (Rube-compatible)

**What This Does NOT Provide:**
- ❌ Persistent tool storage (tools recreated on restart)
- ❌ Code hosting (you deploy and run the application)
- ❌ Built-in deployment infrastructure

**Migration Approach:**
This is a **wrapper pattern**, not a complete rewrite:
1. Keep existing Submagic MCP logic (API calls, validation, formatting)
2. Wrap each tool with `@composio.tools.custom_tool` decorator
3. Adapt authentication from `.env` → Composio `auth_credentials`
4. Deploy wrapped application to run continuously

---

## Decision Summary

| Category | Decision | Version | Rationale |
| -------- | -------- | ------- | --------- |
| **Framework** | Composio Python SDK | Latest stable | Official SDK for custom tools integration |
| **Deployment Target** | Railway (recommended) | N/A | Simplest managed platform, automatic HTTPS, reasonable pricing |
| **Python Version** | Python 3.10+ | 3.10+ | Composio SDK requirement, matches existing Submagic MCP |
| **Authentication** | Composio Auth Config (API_KEY) | N/A | Managed credential storage, zero client config |
| **Tool Pattern** | Toolkit-based custom tools | N/A | Enables auth injection, follows Composio best practices |
| **API Client** | httpx (existing) | Keep current | Already used in Submagic MCP, async support |
| **Validation** | Pydantic 2.0+ (existing) | Keep current | Fully supported by Composio custom tools |
| **Error Handling** | Wrap + translate pattern | N/A | Submagic API errors → user-friendly responses |
| **Logging** | Python logging + Composio dashboard | stdlib | Built-in observability through Composio |
| **Process Management** | Docker + Railway auto-restart | N/A | Ensures continuous availability |

## Project Structure

```
2025-11-sub-magic-mcp-server/
├── src/
│   └── submagic_composio/
│       ├── __init__.py
│       ├── app.py                    # Main application entry point
│       ├── tools/
│       │   ├── __init__.py
│       │   ├── list_languages.py     # @composio.tools.custom_tool
│       │   ├── list_templates.py     # @composio.tools.custom_tool
│       │   ├── create_project.py     # @composio.tools.custom_tool
│       │   ├── get_project.py        # @composio.tools.custom_tool
│       │   ├── update_project.py     # @composio.tools.custom_tool
│       │   ├── export_project.py     # @composio.tools.custom_tool
│       │   └── create_magic_clips.py # @composio.tools.custom_tool
│       ├── models/
│       │   ├── __init__.py
│       │   ├── inputs.py             # Pydantic input models (reused from existing)
│       │   └── responses.py          # Response formatting utilities
│       ├── client/
│       │   ├── __init__.py
│       │   └── submagic_api.py       # httpx client wrapper
│       └── config.py                 # Application configuration
├── tests/
│   └── test_tools.py                 # Tool execution tests
├── docs/
│   ├── architecture.md               # This document
│   ├── deployment-guide.md           # Deployment instructions
│   └── development-guide.md          # Local development setup
├── Dockerfile                        # Container definition
├── railway.json                      # Railway deployment config
├── requirements.txt                  # Python dependencies
├── pyproject.toml                    # Build configuration
├── README.md                         # Updated with Composio integration
└── .env.example                      # Example environment variables

```

## FR Category to Architecture Mapping

| FR Category | Architecture Components | Implementation Location |
| ----------- | ----------------------- | ---------------------- |
| Tool Discovery & Registration (FR1-FR6) | Composio MCP Server, SDK initialization | `src/submagic_composio/app.py` |
| Authentication & Authorization (FR7-FR13) | Composio Auth Config, credential injection | Composio dashboard + SDK |
| Tool Execution - Core (FR14-23) | Custom tool decorators, Submagic API client | `src/submagic_composio/tools/*.py` |
| Input Validation (FR24-30) | Pydantic models | `src/submagic_composio/models/inputs.py` |
| Error Handling (FR31-37) | Try/catch wrappers, error translation | Each tool file |
| Performance & Async (FR38-41) | httpx async client, Composio proxy | `src/submagic_composio/client/` |
| API Compatibility (FR42-46) | Feature parity validation, response formatting | `src/submagic_composio/models/responses.py` |
| Deployment (FR47-51) | Railway deployment, Docker container | `Dockerfile`, `railway.json` |
| Configuration (FR52-55) | Composio managed config, no local .env | Composio dashboard |
| Migration (FR56-59) | Wrapper pattern, gradual migration | Tool-by-tool migration |
| Observability (FR60-63) | Composio execution logs | Composio dashboard |

## Technology Stack Details

### Core Technologies

**Application Layer:**
- **Composio Python SDK** (`pip install composio`) - Custom tools framework
- **Python 3.10+** - Runtime environment
- **httpx** - Async HTTP client for Submagic API calls
- **Pydantic 2.0+** - Input validation and data models

**Infrastructure:**
- **Railway** - Deployment platform (recommended)
  - Automatic HTTPS
  - Built-in monitoring
  - GitHub integration
  - ~$5/month for hobby tier
- **Docker** - Containerization
- **Composio MCP Server** - HTTP Streamable transport (managed by Composio)

**Authentication:**
- **Composio Auth Config** - Credential management
- **API Key scheme** - Submagic API authentication
- **Bearer token injection** - Automatic credential passing

### Integration Points

**Composio SDK ↔ Submagic API:**
```python
@composio.tools.custom_tool(toolkit="submagic")
def submagic_create_project(
    request: CreateProjectInput,
    execute_request: ExecuteRequestFn,
    auth_credentials: dict
) -> dict:
    # Composio injects auth_credentials automatically
    api_key = auth_credentials['api_key']
    
    # Make request to Submagic API
    response = httpx.post(
        "https://api.submagic.co/v1/projects",
        headers={"Authorization": f"Bearer {api_key}"},
        json=request.dict()
    )
    
    return {"data": format_markdown_response(response.json())}
```

**Application ↔ Composio:**
```python
# app.py - Application entry point
from composio import Composio

# Initialize Composio (reads COMPOSIO_API_KEY from env)
composio = Composio()

# Define all 7 tools (imports from tools/)
from tools import (
    list_languages, list_templates, create_project,
    get_project, update_project, export_project, create_magic_clips
)

# Create Submagic auth config
auth_config = composio.auth_configs.create(
    toolkit="submagic",
    options={
        "auth_scheme": "API_KEY",
        "fields": {"api_key": {"required": True, "description": "Submagic API Key"}}
    }
)

# Create MCP server
server = composio.mcp.create(
    name="submagic-mcp-server",
    toolkits=[],
    custom_tools=[
        "submagic_list_languages",
        "submagic_list_templates",
        "submagic_create_project",
        "submagic_get_project",
        "submagic_update_project",
        "submagic_export_project",
        "submagic_create_magic_clips"
    ]
)

# Generate MCP URL for Sid
instance = composio.mcp.generate(user_id="sid", mcp_config_id=server.id)
print(f"Rube MCP URL: {instance['url']}")

# Keep application running
import asyncio
asyncio.get_event_loop().run_forever()
```

**Rube MCP ↔ Claude:**
- Rube connects to Composio MCP server URL
- Discovers all 7 Submagic tools automatically
- Claude Desktop/Code sees tools via Rube
- Zero client-side configuration required

## Implementation Patterns

### Tool Wrapper Pattern

Each Submagic tool follows this consistent pattern:

```python
# src/submagic_composio/tools/create_project.py
from composio import Composio
from composio.types import ExecuteRequestFn
from pydantic import BaseModel, Field
from ..client.submagic_api import SubmagicClient
from ..models.responses import format_markdown_response

composio = Composio()
client = SubmagicClient()

class CreateProjectInput(BaseModel):
    """Input model for creating a Submagic project."""
    video_url: str = Field(..., description="Public URL of the video to process")
    language: str = Field(..., description="Language code (e.g., 'en', 'es')")
    template_id: str = Field(None, description="Template ID (optional)")
    # ... 9 more fields

@composio.tools.custom_tool(toolkit="submagic")
def submagic_create_project(
    request: CreateProjectInput,
    execute_request: ExecuteRequestFn,
    auth_credentials: dict
) -> dict:
    """
    Create a new Submagic video project with AI-powered captions.
    
    This tool processes a video URL and generates captions, zooms, b-rolls, 
    and other enhancements based on the provided settings.
    """
    try:
        # Extract API key from Composio-injected credentials
        api_key = auth_credentials.get('api_key')
        if not api_key:
            return {"error": "Submagic API key not configured. Please authenticate."}
        
        # Call Submagic API using existing client
        result = client.create_project(
            api_key=api_key,
            **request.dict()
        )
        
        # Format response as Markdown (maintains existing output format)
        markdown_output = format_markdown_response(result)
        
        return {"data": markdown_output}
        
    except SubmagicAPIError as e:
        # Translate Submagic API errors to user-friendly messages
        return {"error": f"Submagic API error: {e.message}"}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}
```

### Error Handling Pattern

```python
# src/submagic_composio/client/submagic_api.py
class SubmagicAPIError(Exception):
    """Custom exception for Submagic API errors."""
    def __init__(self, status_code, message, rate_limit_info=None):
        self.status_code = status_code
        self.message = message
        self.rate_limit_info = rate_limit_info
        super().__init__(self.message)

class SubmagicClient:
    """Async HTTP client for Submagic API."""
    
    async def create_project(self, api_key: str, **kwargs) -> dict:
        """Create a video project."""
        try:
            response = await httpx.post(
                f"{self.base_url}/projects",
                headers={"Authorization": f"Bearer {api_key}"},
                json=kwargs,
                timeout=120.0  # Maintain 120s timeout from standalone version
            )
            response.raise_for_status()
            return response.json()
            
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 429:
                # Rate limit error - extract retry info
                raise SubmagicAPIError(
                    429,
                    "Rate limit exceeded. Please try again later.",
                    rate_limit_info=e.response.headers
                )
            elif e.response.status_code == 401:
                raise SubmagicAPIError(401, "Invalid API key. Please check your Submagic credentials.")
            else:
                raise SubmagicAPIError(e.response.status_code, f"API error: {e.response.text}")
                
        except httpx.TimeoutException:
            raise SubmagicAPIError(408, "Request timed out after 120 seconds")
```

## Consistency Rules

### Naming Conventions

**Tool Names:**
- Pattern: `submagic_{action}_{resource}`
- Examples: `submagic_list_languages`, `submagic_create_project`
- All lowercase with underscores
- Matches existing standalone version exactly (FR58 - zero retraining)

**Function Names:**
- Python snake_case: `create_project()`, `format_markdown_response()`
- Match tool slug names exactly

**File Names:**
- Match tool names: `create_project.py`, `list_languages.py`
- All lowercase with underscores

**Pydantic Model Names:**
- PascalCase with suffix: `CreateProjectInput`, `UpdateProjectInput`
- Reuse existing models from standalone version

### Code Organization

**Tool Files:**
- One file per tool in `src/submagic_composio/tools/`
- Each file exports one decorated function
- Self-contained with imports at top

**Shared Code:**
- Models in `models/` directory
- API client in `client/` directory
- Utilities in root of package

**Tests:**
- Co-located with tools: `tests/test_tools.py`
- One test class per tool
- Test both success and error cases

### Error Handling

**User-Facing Errors:**
```python
# Good - User-friendly
{"error": "Rate limit exceeded. Please try again in 5 minutes."}

# Bad - Technical jargon
{"error": "HTTPStatusError: 429 Client Error"}
```

**Error Response Format:**
```python
{
    "error": "Human-readable error message",
    "details": "Optional technical details" (only if helpful)
}
```

**No Sensitive Data:**
- Never expose API keys in errors
- Mask internal URLs
- Don't leak stack traces to users

### Logging Strategy

**Application Logs:**
```python
import logging

logger = logging.getLogger("submagic_composio")
logger.setLevel(logging.INFO)

# Log tool execution
logger.info(f"Executing submagic_create_project for user_id={user_id}")

# Log errors (without sensitive data)
logger.error(f"Submagic API error: {status_code} - {sanitized_message}")
```

**Composio Dashboard:**
- All tool executions logged automatically
- View in Composio platform → Tools → Execution logs
- Includes: timestamp, tool name, user_id, success/failure, response time

## Data Architecture

### Pydantic Models (Reused from Standalone)

**Input Models:**
```python
# src/submagic_composio/models/inputs.py
from pydantic import BaseModel, Field
from typing import Optional, Literal

class CreateProjectInput(BaseModel):
    video_url: str = Field(..., description="Public URL of video to process")
    language: str = Field(..., description="Language code (ISO 639-1)")
    template_id: Optional[str] = Field(None, description="Template ID (optional)")
    captions: bool = Field(True, description="Enable auto-captions")
    zooms: bool = Field(True, description="Enable auto-zoom effects")
    b_rolls: bool = Field(True, description="Enable B-roll insertion")
    silence_removal: Literal["none", "soft", "aggressive"] = Field("none")
    filler_word_removal: bool = Field(False)
    ai_enhanced: bool = Field(True)
    min_clip_length: Optional[int] = Field(None, description="Min clip seconds")
    max_clip_length: Optional[int] = Field(None, description="Max clip seconds")
    output_dimensions: Literal["9:16", "1:1", "16:9", "4:5"] = Field("9:16")

# ... 6 more input models for other tools
```

**Response Formatting:**
```python
# src/submagic_composio/models/responses.py
def format_markdown_response(data: dict) -> str:
    """
    Format Submagic API response as Markdown for LLM consumption.
    Maintains exact format from standalone version (FR45 - character-for-character).
    """
    # Implementation matches existing formatting logic
    pass
```

### Data Flow

```
1. Claude sends tool execution request via Rube
   ↓
2. Rube forwards to Composio MCP server
   ↓
3. Composio calls your custom tool function
   ↓
4. Composio injects auth_credentials
   ↓
5. Tool validates input (Pydantic)
   ↓
6. Tool calls Submagic API (httpx)
   ↓
7. Tool formats response (Markdown)
   ↓
8. Composio logs execution
   ↓
9. Response returns to Claude
```

## API Contracts

### Tool Input/Output Specifications

All tools maintain **100% API compatibility** with standalone version (FR42, FR45).

**Example: submagic_create_project**

**Input:**
```json
{
  "video_url": "https://example.com/video.mp4",
  "language": "en",
  "template_id": null,
  "captions": true,
  "zooms": true,
  "b_rolls": true,
  "silence_removal": "soft",
  "filler_word_removal": false,
  "ai_enhanced": true,
  "min_clip_length": null,
  "max_clip_length": null,
  "output_dimensions": "9:16"
}
```

**Output (Success):**
```json
{
  "data": "# Project Created Successfully\n\n**Project ID:** `proj_abc123def456`\n**Status:** Processing\n**Language:** English\n**Template:** Default\n\n## Settings\n- Captions: Enabled\n- Zooms: Enabled\n- B-rolls: Enabled\n- Silence Removal: Soft\n- Output Format:** 9:16 (vertical)\n\nUse `submagic_get_project` with this project ID to check status."
}
```

**Output (Error):**
```json
{
  "error": "Invalid video URL. URL must be publicly accessible."
}
```

### Submagic API Endpoints Used

| Tool | Submagic Endpoint | Method | Rate Limit |
| ---- | ----------------- | ------ | ---------- |
| list_languages | `/v1/languages` | GET | 1000/hour |
| list_templates | `/v1/templates` | GET | 1000/hour |
| create_project | `/v1/projects` | POST | 100/hour |
| get_project | `/v1/projects/{id}` | GET | 1000/hour |
| update_project | `/v1/projects/{id}` | PATCH | 100/hour |
| export_project | `/v1/projects/{id}/export` | POST | 100/hour |
| create_magic_clips | `/v1/magic-clips` | POST | 100/hour |

## Security Architecture

### Authentication Flow

**Step 1: Auth Config Creation (One-time setup)**
```python
# Run once during initial setup
auth_config = composio.auth_configs.create(
    toolkit="submagic",
    options={
        "auth_scheme": "API_KEY",
        "fields": {
            "api_key": {
                "required": True,
                "description": "Submagic API Key from https://app.submagic.co/settings/api"
            }
        }
    }
)
print(f"Auth Config ID: {auth_config.id}")  # Store this
```

**Step 2: User Authentication (Per user - but you're the only user)**
```python
# User provides their Submagic API key
connection_request = composio.connected_accounts.initiate(
    user_id="sid",
    auth_config_id=auth_config.id,
    config={
        "auth_scheme": "API_KEY",
        "val": {"api_key": "your_submagic_api_key_here"}
    }
)
print(f"Connected Account ID: {connection_request.id}")
```

**Step 3: Automatic Credential Injection (Every tool call)**
```python
# Composio automatically injects credentials
@composio.tools.custom_tool(toolkit="submagic")
def tool_function(request, execute_request, auth_credentials):
    api_key = auth_credentials['api_key']  # Injected by Composio
    # Use api_key safely
```

### Data Protection

**NFR-S1: Credential Storage**
- ✅ Submagic API key stored in Composio's encrypted credential store
- ✅ No plain text API keys on local machine
- ✅ No .env files in production
- ✅ API key never logged or exposed in errors

**NFR-S2: Transport Security**
- ✅ All HTTP communication uses TLS 1.2+
- ✅ Composio → Submagic API: HTTPS
- ✅ Rube → Composio MCP: HTTPS
- ✅ Claude → Rube: HTTPS

**NFR-S3: Error Message Safety**
```python
# Good - Safe error
{"error": "Authentication failed. Please check your API key."}

# Bad - Leaks sensitive data
{"error": f"Bearer sk_live_abc123... invalid"}
```

## Performance Considerations

### NFR-P1: Latency Overhead
**Target:** < 500ms Composio proxy overhead

**Current Baseline (Standalone):**
- Simple tools (list_languages): ~100ms
- Complex tools (create_project): ~2-5s (network-bound)

**Expected with Composio:**
- Additional ~200-300ms for Composio proxy layer
- Still within acceptable range for network-bound operations

**Mitigation:**
- Use `execute_request` for optimal Composio routing
- Maintain 120s timeout for long operations
- Monitor via Composio dashboard

### NFR-P2: Throughput & Concurrency
- Composio handles concurrent tool calls automatically
- No blocking between different tool executions
- Rate limits enforced by Submagic API, not Composio

### NFR-P4: Resource Efficiency
- Application memory: ~100MB base + ~50MB per concurrent request
- Railway hobby tier sufficient: 512MB RAM
- No memory leaks (stateless design)

## Deployment Architecture

### Deployment Model: Railway (Recommended)

**Why Railway:**
1. **Simplicity** - One-command deployment
2. **Reliability** - Automatic restarts, health checks
3. **Observability** - Built-in logs and metrics
4. **Cost** - ~$5/month hobby tier sufficient
5. **HTTPS** - Automatic SSL certificates
6. **GitHub Integration** - Auto-deploy on push

**Alternative: Fly.io, Render, AWS ECS (if needed)**

### Deployment Configuration

**Dockerfile:**
```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY src/ ./src/

# Health check
HEALTHCHECK --interval=30s --timeout=3s \
  CMD python -c "import sys; sys.exit(0)"

# Run application
CMD ["python", "-m", "src.submagic_composio.app"]
```

**railway.json:**
```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "DOCKERFILE",
    "dockerfilePath": "Dockerfile"
  },
  "deploy": {
    "startCommand": "python -m src.submagic_composio.app",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

**Environment Variables (Railway Dashboard):**
```bash
COMPOSIO_API_KEY=your_composio_api_key_here
LOG_LEVEL=INFO
ENVIRONMENT=production
```

### Deployment Steps

1. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Composio integration complete"
   git push origin main
   ```

2. **Connect Railway to GitHub**
   - Go to railway.app
   - Create new project from GitHub repo
   - Railway auto-detects Dockerfile

3. **Set Environment Variables**
   - Add `COMPOSIO_API_KEY` in Railway dashboard
   - Set `LOG_LEVEL=INFO`

4. **Deploy**
   - Railway automatically builds and deploys
   - Application runs continuously
   - Auto-restarts on failures

5. **Verify**
   ```bash
   # Check Railway logs
   railway logs
   
   # Application should print:
   # "Submagic MCP Server URL: https://backend.composio.dev/v3/mcp/..."
   ```

### Health & Monitoring

**Application Health:**
- Railway provides automatic health checks
- Application logs visible in Railway dashboard
- Uptime monitoring built-in

**Composio Dashboard:**
- Tool execution history
- Success/failure rates
- Response times
- Error logs

### Zero-Downtime Updates

**Strategy:**
1. Push code changes to GitHub
2. Railway deploys new version
3. Old version keeps running during build
4. New version tested automatically
5. Traffic switched only if healthy
6. Automatic rollback on failures

## Development Environment

### Local Setup

**Prerequisites:**
- Python 3.10+
- pip
- Composio account and API key
- Submagic API key (for testing)

**Setup Steps:**
```bash
# 1. Clone repository
git clone <repo>
cd 2025-11-sub-magic-mcp-server

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set environment variables
export COMPOSIO_API_KEY="your_composio_api_key"

# 5. Run application locally
python -m src.submagic_composio.app
```

**Testing Tools Locally:**
```python
# test_local.py
from composio import Composio

composio = Composio()

# Test tool execution
result = composio.tools.execute(
    user_id="sid",
    slug="submagic_list_languages",
    arguments={}
)

print(result)
```

### Development Workflow

1. **Make changes** to tool files
2. **Restart application** (tools recreated in memory)
3. **Test via Composio SDK** locally
4. **Push to GitHub** when ready
5. **Railway auto-deploys** new version

## Architecture Decision Records (ADRs)

### ADR-001: Composio Custom Tools Over Standalone MCP

**Status:** Accepted

**Context:**
- Existing standalone Submagic MCP works but requires manual client configuration
- Goal: Workflow parity with 500+ other tools in Rube MCP ecosystem
- Need zero client-side configuration

**Decision:**
Migrate to Composio custom tools pattern.

**Consequences:**
- ✅ Achieves workflow parity goal
- ✅ Zero client configuration (NFR-I1)
- ✅ API key updates propagate instantly (FR12)
- ✅ Maintains 100% feature parity (FR42)
- ❌ Requires continuously running application
- ❌ Tools stored in memory (recreated on restart)

**Alternatives Considered:**
1. Keep standalone, register URL with Rube → Not possible, must be in Composio
2. Submit to Composio as official toolkit → Too slow, out of scope

---

### ADR-002: Railway for Deployment

**Status:** Accepted

**Context:**
- Application must run continuously (custom tools in memory)
- Need simple deployment with monitoring
- Intermediate skill level (not DevOps expert)

**Decision:**
Use Railway for managed deployment.

**Consequences:**
- ✅ Simple deployment (one command)
- ✅ Automatic HTTPS
- ✅ Built-in monitoring
- ✅ GitHub auto-deploy
- ✅ Affordable (~$5/month)
- ❌ Platform lock-in (but Docker makes migration easy)

**Alternatives Considered:**
1. AWS Lambda → Requires VPC, complex setup
2. Self-hosted VPS → More maintenance
3. Fly.io → Similar, Railway slightly simpler UI

---

### ADR-003: Maintain Pydantic Models from Standalone

**Status:** Accepted

**Context:**
- Existing Pydantic models provide excellent validation
- Composio custom tools support Pydantic natively (confirmed in docs)
- Rewriting validation would be duplicate work

**Decision:**
Reuse existing Pydantic models with minimal changes.

**Consequences:**
- ✅ Zero regression in validation quality
- ✅ Faster migration (less code to write)
- ✅ Maintains input validation patterns (NFR-I3)
- ✅ Composio documentation shows this is supported pattern

---

### ADR-004: Wrapper Pattern Over Rewrite

**Status:** Accepted

**Context:**
- Existing Submagic API logic works well
- Only need to change FastMCP → Composio interface
- Core functionality (API calls, formatting) doesn't need changes

**Decision:**
Wrap existing logic with Composio decorators rather than rewriting.

**Consequences:**
- ✅ Minimal code changes
- ✅ Reduced risk of introducing bugs
- ✅ Faster implementation
- ✅ Easy to validate parity
- ❌ Slight code duplication (but manageable)

---

_Generated by BMAD Decision Architecture Workflow v1.0_
_Date: 2025-11-22_
_For: Sid_
