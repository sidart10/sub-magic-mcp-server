# Configuration & Security - Submagic MCP Server

## Overview

The Submagic MCP Server uses **environment-based configuration** with a focus on secure API key management. The server is designed to be stateless and requires minimal configuration.

---

## Configuration Management

### Environment Variables

**Primary Configuration Method:** Environment variables

#### Required Variables

| Variable | Required | Description | Example |
|----------|----------|-------------|---------|
| `SUBMAGIC_API_KEY` | **YES** | Submagic API key from dashboard | `sk-abc123...` |

#### How to Set

**Option 1: Claude Desktop Config**
```json
{
  "mcpServers": {
    "submagic": {
      "command": "python",
      "args": ["-m", "submagic_mcp"],
      "env": {
        "SUBMAGIC_API_KEY": "sk-your-api-key-here"
      }
    }
  }
}
```

**Option 2: .env File (Development)**
```bash
# .env
SUBMAGIC_API_KEY=sk-your-api-key-here
```

**Option 3: Shell Export**
```bash
export SUBMAGIC_API_KEY="sk-your-api-key-here"
```

**Option 4: System Environment**
- Linux/Mac: Add to `~/.bashrc` or `~/.zshrc`
- Windows: System Environment Variables

---

## Security Implementation

### API Key Management

#### Storage

**✅ Secure Practices (Used):**
- API key stored in environment variables (not in code)
- No hardcoding of secrets
- No version control of sensitive data
- Key read at runtime from environment

**❌ Insecure Practices (Avoided):**
- Hardcoded API keys in source code
- Committing keys to git
- Storing keys in application code
- Passing keys as command-line arguments

#### Retrieval

**Function:** `get_api_key()`

**Location:** `src/submagic_mcp/__init__.py`

**Implementation:**
```python
def get_api_key() -> str:
    """Get Submagic API key from environment"""
    api_key = os.getenv("SUBMAGIC_API_KEY")
    if not api_key:
        raise ValueError(
            "SUBMAGIC_API_KEY environment variable is required. "
            "Get your API key from https://app.submagic.co/signup"
        )
    return api_key
```

**Security Features:**
- Fails fast if key not present (prevents unsafe operation)
- Clear error message with instructions
- Key validated on first use (lazy loading)
- No logging or printing of key value

#### Transmission

**Method:** HTTPS with custom header

**Header:** `x-api-key`

**Transport Security:**
- All requests to `https://api.submagic.co/v1` (TLS encrypted)
- API key transmitted in header (not URL parameters)
- httpx library with default security settings
- 120-second timeout to prevent hung connections

**Implementation:**
```python
headers = {
    "x-api-key": api_key,
    "Content-Type": "application/json"
}
```

---

### Authentication Flow

```
1. Server starts
   ↓
2. First API request initiated
   ↓
3. get_api_key() called
   ↓
4. Read SUBMAGIC_API_KEY from environment
   ↓
5. If missing → Raise ValueError with helpful message
   ↓
6. If present → Add to request headers
   ↓
7. HTTPS request to api.submagic.co
   ↓
8. API validates key server-side
   ↓
9. Response returned (success or 401 Unauthorized)
```

---

### Error Handling Security

#### Authentication Errors (401)

**Detection:**
```python
if response.status_code == 401:
    return {
        "error": "Authentication failed",
        "message": "Invalid API key. Check your SUBMAGIC_API_KEY environment variable."
    }
```

**Security Considerations:**
- Doesn't leak actual key value in error messages
- Provides actionable remediation steps
- No verbose stack traces to end users

#### Rate Limiting (429)

**Detection:**
```python
if response.status_code == 429:
    return {
        "error": "Rate limit exceeded",
        "message": "You've hit the rate limit for this operation. Please wait and try again.",
        "limits": {
            "lightweight_operations": "1000 requests/hour",
            "standard_operations": "500 requests/hour",
            "upload_operations": "500 requests/hour"
        }
    }
```

**Security Benefits:**
- Prevents abuse/DoS attempts
- Educates user about limits
- Graceful degradation

---

## Input Validation

### Pydantic Models

**Purpose:** Validate ALL user inputs before API transmission

**Models Defined:**
1. `CreateProjectInput` - Project creation validation
2. `GetProjectInput` - Project ID validation
3. `UpdateProjectInput` - Update parameters validation
4. `ExportProjectInput` - Export settings validation
5. `CreateMagicClipsInput` - Magic clips validation

### Validation Rules

#### String Validation
- Length limits (e.g., title: 1-100 chars)
- Pattern matching (e.g., language codes: `^[a-z]{2}(-[A-Z]{2})?$`)
- URL format checking

#### Numeric Validation
- Range constraints (e.g., fps: 1-60, width: 100-4000)
- Integer vs float typing
- Percentage bounds (0-100)

#### Array Validation
- Maximum length (e.g., dictionary: max 100 items)
- Type validation for elements
- Structure validation for objects

#### Custom Validation
```python
@field_validator('template_name', 'user_theme_id')
def validate_template_theme_exclusivity(cls, v, info):
    """Ensure template_name and user_theme_id are not both provided"""
    if info.data.get('template_name') and info.data.get('user_theme_id'):
        raise ValueError("Cannot use both template_name and user_theme_id")
    return v
```

### Validation Benefits

**Security:**
- Prevents injection attacks (strict typing)
- Blocks malformed requests before API call
- Reduces attack surface
- Validates business logic constraints

**Reliability:**
- Catches errors early (client-side)
- Saves API quota (no wasted requests)
- Clear error messages for debugging
- Type safety throughout codebase

---

## Network Security

### HTTP Client Configuration

**Library:** httpx (async)

**Timeout:** 120 seconds

**Configuration:**
```python
async with httpx.AsyncClient(timeout=120.0) as client:
    response = await client.request(
        method=method,
        url=url,
        json=data,
        params=params,
        headers=headers
    )
```

**Security Features:**
- Timeout prevents resource exhaustion
- Async client prevents blocking
- Connection pooling with limits
- TLS certificate verification (default enabled)

### Error Handling

**Covered Scenarios:**
1. **Timeout** - Connection or read timeout
2. **HTTP Errors** - 4xx/5xx status codes
3. **Network Errors** - DNS, connection refused
4. **JSON Parsing** - Malformed response handling

**Implementation:**
```python
try:
    response.raise_for_status()
    return response.json()
except httpx.HTTPStatusError as e:
    # Parse error from API response
except httpx.TimeoutException:
    # Handle timeout gracefully
except Exception as e:
    # Catch-all for unexpected errors
```

---

## Data Privacy

### No Data Persistence

**Stateless Design:**
- Server does NOT store any user data
- No database or file storage
- No caching of API responses
- No logging of sensitive information

**Data Flow:**
```
AI Agent → MCP Server → Submagic API
                ↓
         Response returned
                ↓
         Server forgets data
```

### Temporary Data

**In-Memory Only:**
- Request parameters during processing
- API responses during formatting
- Truncated for MCP protocol (25,000 char limit)
- Garbage collected after response sent

**Not Stored:**
- Video URLs
- Project IDs
- Video content
- User preferences
- API responses
- Error logs

---

## Secure Coding Practices

### Implemented

✅ **Input Validation** - Pydantic models for all inputs

✅ **Output Encoding** - Markdown formatting, safe truncation

✅ **Error Handling** - No stack traces to end users

✅ **Secrets Management** - Environment variables only

✅ **HTTPS Only** - All API communication encrypted

✅ **Timeout Protection** - Prevents resource exhaustion

✅ **Type Safety** - Python type hints throughout

✅ **Dependency Security** - Minimal dependencies, version pinning

---

## Testing Security

### Test Suite Security

**File:** `tests/test_server.py`

**Secure Practices:**
1. Loads API key from `.env` (not hardcoded)
2. Only displays first 10 chars of key (`api_key[:10]...`)
3. Validates key format before use
4. Exits cleanly on authentication failure

**Test Coverage:**
- API key loading and validation
- Tool registration integrity
- Live API connectivity (read-only operations)

**Security Note:** Tests only call read-only endpoints (list_languages, list_templates) to avoid quota consumption.

---

## Configuration Files

### pyproject.toml

**Security Metadata:**
```toml
[project]
name = "submagic-mcp-server"
license = {text = "MIT"}
requires-python = ">=3.8"
```

**Dependencies with Security in Mind:**
- `mcp>=1.0.0` - Official MCP SDK
- `httpx>=0.27.0` - Modern, secure HTTP client
- `pydantic>=2.0.0` - Type-safe validation
- `python-dotenv>=1.0.0` - Secure env loading

**Note:** Version minimums specified, allowing security patches

### server.json

**MCP Registry Configuration:**
```json
{
  "name": "io.github.sidart10/submagic-mcp-server",
  "version": "1.1.0",
  "packages": [{
    "registryType": "pypi",
    "identifier": "submagic-mcp-server",
    "transport": {"type": "stdio"}
  }]
}
```

**Security:**
- stdio transport (no network ports exposed)
- Package verified via PyPI
- Cryptographic signatures on PyPI

---

## Deployment Security

### Recommended Setup

**Claude Desktop (Most Secure):**
```json
{
  "mcpServers": {
    "submagic": {
      "command": "python",
      "args": ["-m", "submagic_mcp"],
      "env": {
        "SUBMAGIC_API_KEY": "sk-your-key-here"
      }
    }
  }
}
```

**Benefits:**
- Key stored in Claude's config (user-controlled)
- No shared environment variables
- Isolated per-user setup
- Easy rotation (edit config, restart Claude)

### Development Setup

**Use .env File:**
```bash
# .env (NEVER commit to git!)
SUBMAGIC_API_KEY=sk-dev-key-here
```

**Add to .gitignore:**
```
.env
.env.local
*.env
```

### Production Considerations

**Not Applicable:** This is a client-side tool, not a server deployment. Each user runs their own instance with their own API key.

---

## Security Checklist

### For Users

- [ ] Get API key from official source (https://app.submagic.co)
- [ ] Store key in environment variable or Claude config
- [ ] Never commit API key to version control
- [ ] Don't share API key in screenshots or logs
- [ ] Rotate key if potentially exposed
- [ ] Use read-only permissions if available (future Submagic feature)

### For Developers

- [ ] Never hardcode API keys
- [ ] Validate all user inputs with Pydantic
- [ ] Use HTTPS for all API communication
- [ ] Implement proper error handling
- [ ] Set reasonable timeouts
- [ ] Don't log sensitive data
- [ ] Keep dependencies up to date
- [ ] Follow principle of least privilege

---

## Threat Model

### Threats Mitigated

✅ **API Key Exposure**
- Stored in environment, not code
- Not logged or printed
- TLS encryption in transit

✅ **Injection Attacks**
- Pydantic validation prevents malformed input
- Type checking at runtime
- Pattern matching for formats

✅ **Denial of Service**
- Timeout protection (120s)
- Stateless design (no resource accumulation)
- Rate limiting awareness

✅ **Man-in-the-Middle**
- HTTPS/TLS for all API communication
- Certificate verification enabled

### Residual Risks

⚠️ **Shared Environment**
- If multiple users share a machine, environment variables may be accessible
- **Mitigation:** Use user-specific config (Claude Desktop config)

⚠️ **API Key Rotation**
- No built-in key rotation mechanism
- **Mitigation:** Manual rotation via Submagic dashboard + config update

⚠️ **Rate Limit Exhaustion**
- Malicious or buggy client could exhaust quota
- **Mitigation:** Submagic enforces server-side rate limits

---

## Compliance & Best Practices

### Security Standards

**OWASP Top 10 Considerations:**
1. **A01: Broken Access Control** - N/A (stateless, user-scoped API keys)
2. **A02: Cryptographic Failures** - Mitigated (HTTPS, no storage)
3. **A03: Injection** - Mitigated (Pydantic validation)
4. **A04: Insecure Design** - Mitigated (secure-by-default patterns)
5. **A05: Security Misconfiguration** - Mitigated (minimal config, secure defaults)
6. **A06: Vulnerable Components** - Monitored (dependency updates)
7. **A07: Identity Failures** - Mitigated (API key validation)
8. **A08: Data Integrity** - Mitigated (HTTPS, validation)
9. **A09: Logging Failures** - N/A (no sensitive logging)
10. **A10: SSRF** - Mitigated (controlled API endpoints only)

### Privacy Best Practices

- **Data Minimization** - No unnecessary data collection
- **Purpose Limitation** - Data used only for API requests
- **Storage Limitation** - No persistent storage
- **Transparency** - Clear documentation of data flow

---

## Incident Response

### If API Key is Compromised

1. **Immediate Action:**
   - Log into Submagic dashboard (https://app.submagic.co)
   - Navigate to API settings
   - Regenerate API key
   
2. **Update Configuration:**
   - Update environment variable with new key
   - Update Claude Desktop config
   - Restart Claude Desktop
   
3. **Verification:**
   - Run test suite: `python tests/test_server.py`
   - Verify tools work in Claude
   
4. **Prevention:**
   - Review how key was exposed
   - Check version control for accidental commits
   - Update security practices

### Reporting Security Issues

**Contact:** Report security issues via GitHub Issues (public repo) or directly to author

**Do NOT:**
- Share API keys in issue reports
- Include sensitive data in bug reports
- Post keys in public forums

---

## Version History

**v1.1.0** (Current)
- Full Pydantic v2 validation
- Enhanced error messages
- Magic clips with configurable durations
- Comprehensive security documentation

**v1.0.3**
- Initial stable release
- Basic API key management
- Core MCP tools

---

## References

- **Submagic API Documentation:** https://docs.submagic.co
- **MCP Protocol Spec:** https://modelcontextprotocol.io
- **httpx Security:** https://www.python-httpx.org/advanced/#ssl-certificates
- **Pydantic Validation:** https://docs.pydantic.dev/latest/concepts/validators/

---

**Last Updated:** 2025-11-21

**Security Review:** Regular updates recommended with dependency upgrades

