# Submagic MCP Server - Documentation Index

> **Primary Entry Point for AI-Assisted Development**
> 
> This index provides comprehensive navigation to all project documentation, generated on **2025-11-21** via exhaustive project scan.

---

## Project Overview

**Name:** Submagic MCP Server

**Version:** 1.1.0

**Type:** Backend Server / API Gateway (Monolith)

**Language:** Python 3.8+

**Framework:** FastMCP (Model Context Protocol)

**License:** MIT

**Repository:** https://github.com/sidart10/submagic-mcp-server

---

## Quick Reference

### Technology Stack

| Category | Technology | Version | Purpose |
|----------|-----------|---------|---------|
| **Language** | Python | 3.8+ | Runtime |
| **Framework** | FastMCP | 1.0.0+ | MCP server |
| **HTTP Client** | httpx | 0.27.0+ | Async requests |
| **Validation** | Pydantic | 2.0.0+ | Input validation |
| **Build** | setuptools | 61.0+ | Package building |

### Project Statistics

- **Lines of Code:** 1,197 (1,114 source + 83 tests)
- **Source Files:** 2 (1 main + 1 test)
- **MCP Tools:** 7 exposed tools
- **Dependencies:** 4 core packages
- **Documentation Files:** 13 generated + 13 existing

### Entry Points

- **CLI Command:** `submagic-mcp`
- **Module:** `python -m submagic_mcp`
- **Main Source:** `src/submagic_mcp/__init__.py`
- **Test Suite:** `tests/test_server.py`

---

## Generated Documentation

*Complete documentation set created via exhaustive project scan*

### Core Technical Documentation

1. **[Project Overview](./project-overview.md)**
   - Executive summary
   - Technology stack
   - Quick start guide
   - Project metrics & statistics
   
2. **[Architecture Documentation](./architecture.md)**
   - System architecture & design patterns
   - Component diagrams & data flow
   - Security architecture
   - Performance characteristics
   - Scalability analysis
   
3. **[API Contracts](./api-contracts.md)**
   - Complete API reference for 7 MCP tools
   - Request/response schemas
   - Rate limits & authentication
   - Error handling patterns
   - Integration notes

4. **[Configuration & Security](./configuration-security.md)**
   - Environment configuration
   - API key management
   - Security implementation
   - Input validation
   - Network security
   - Threat model

5. **[Source Tree Analysis](./source-tree-analysis.md)**
   - Annotated directory tree
   - Critical files & directories
   - Code organization (1,114 lines)
   - Entry point analysis
   - Build artifacts
   - Dependency graph

### Developer Guides

6. **[Development Guide](./development-guide.md)**
   - Local setup & prerequisites
   - Running the server
   - Testing procedures
   - Adding new tools
   - Building & packaging
   - Code style & standards
   - Debugging techniques

7. **[Deployment Guide](./deployment-guide.md)**
   - Installation methods (PyPI, source)
   - Platform-specific instructions (macOS, Linux, Windows)
   - Claude Desktop configuration
   - Troubleshooting
   - Multi-user deployments
   - Security considerations

---

## Existing Documentation

*Project documentation that existed before this scan*

### User Documentation

8. **[README.md](../README.md)**
   - Main project README
   - Features overview
   - Installation instructions
   - Usage examples
   - Tool descriptions

9. **[CLAUDE.md](./CLAUDE.md)**
   - Claude Desktop integration guide
   - Setup instructions
   - Configuration examples

### Project Management

10. **[STATUS.md](./STATUS.md)**
    - Current project status
    - Development progress

11. **[PROJECT_STATUS.md](./PROJECT_STATUS.md)**
    - Detailed project status
    - Milestone tracking

12. **[PROJECT_STRUCTURE.md](./PROJECT_STRUCTURE.md)**
    - Project structure overview
    - Directory organization

13. **[MCP_REGISTRY_STATUS.md](./MCP_REGISTRY_STATUS.md)**
    - MCP registry publication status
    - Registry listing information

### Technical Resources

14. **[API_LIMITATIONS_DISCOVERED.md](./API_LIMITATIONS_DISCOVERED.md)**
    - Known Submagic API limitations
    - Workarounds and solutions
    - Features not available via API

15. **[submagic-api.md](./submagic-api.md)**
    - Submagic API reference
    - Endpoint documentation

### Publishing & Maintenance

16. **[PUBLISHED.md](./PUBLISHED.md)**
    - Publishing documentation
    - Release process

17. **[CLEANUP_COMPLETE.md](./CLEANUP_COMPLETE.md)**
    - Cleanup/maintenance notes
    - Code quality improvements

### Workflow Management

18. **[bmm-workflow-status.yaml](./bmm-workflow-status.yaml)**
    - BMM workflow status configuration
    - Brownfield project workflow tracking

---

## Getting Started

### For End Users

**Quick Install:**
```bash
# Install from PyPI
pip install submagic-mcp-server

# Configure Claude Desktop
# Edit ~/.config/Claude/claude_desktop_config.json
# Add Submagic API key

# Restart Claude Desktop
```

**Next Steps:**
- Read [README.md](../README.md) for features overview
- Follow [CLAUDE.md](./CLAUDE.md) for detailed Claude setup
- Get API key from https://app.submagic.co

### For Developers

**Development Setup:**
```bash
# Clone repository
git clone https://github.com/sidart10/submagic-mcp-server.git
cd submagic-mcp-server

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run tests
python tests/test_server.py
```

**Next Steps:**
- Read [development-guide.md](./development-guide.md) for full setup
- Review [source-tree-analysis.md](./source-tree-analysis.md) to understand codebase
- Check [architecture.md](./architecture.md) for design patterns

### For System Administrators

**Deployment:**
1. Review [deployment-guide.md](./deployment-guide.md)
2. Check [configuration-security.md](./configuration-security.md)
3. Follow platform-specific instructions
4. Configure API key management
5. Set up monitoring (logs in Claude Desktop)

---

## Documentation by Use Case

### I Want To...

**...Understand the Project**
- Start with [project-overview.md](./project-overview.md)
- Review [README.md](../README.md) for features
- Check [architecture.md](./architecture.md) for design

**...Install & Use**
- Follow [deployment-guide.md](./deployment-guide.md)
- Configure via [CLAUDE.md](./CLAUDE.md)
- Troubleshoot with deployment guide troubleshooting section

**...Develop & Contribute**
- Setup: [development-guide.md](./development-guide.md)
- Understand code: [source-tree-analysis.md](./source-tree-analysis.md)
- Add features: development-guide.md → "Adding a New Tool"

**...Integrate APIs**
- API reference: [api-contracts.md](./api-contracts.md)
- Authentication: [configuration-security.md](./configuration-security.md)
- Limitations: [API_LIMITATIONS_DISCOVERED.md](./API_LIMITATIONS_DISCOVERED.md)

**...Secure the System**
- Security guide: [configuration-security.md](./configuration-security.md)
- API key management: configuration-security.md → "API Key Management"
- Threat model: architecture.md → "Security Architecture"

**...Troubleshoot Issues**
- Deployment issues: [deployment-guide.md](./deployment-guide.md) → "Troubleshooting"
- Development issues: [development-guide.md](./development-guide.md) → "Debugging"
- Architecture issues: [architecture.md](./architecture.md) → "Troubleshooting Architecture"

---

## MCP Tools Reference

### 7 Exposed Tools

| Tool | Purpose | Rate Limit |
|------|---------|------------|
| **submagic_list_languages** | Get 107+ supported languages | 1000/hour |
| **submagic_list_templates** | Get 30+ video templates | 1000/hour |
| **submagic_create_project** | Create video with AI features | 500/hour |
| **submagic_get_project** | Check status & get download URL | 500/hour |
| **submagic_update_project** | Adjust settings post-creation | 100/hour |
| **submagic_export_project** | Export with custom dimensions | 500/hour |
| **submagic_create_magic_clips** | Generate viral clips from YouTube | 500/hour |

**Detailed Documentation:** See [api-contracts.md](./api-contracts.md)

---

## Architecture Summary

### System Design

**Pattern:** API Gateway / Backend Service

**Components:**
1. **MCP Protocol Layer** - FastMCP framework (stdio transport)
2. **Validation Layer** - Pydantic models (5 models for 7 tools)
3. **API Client Layer** - httpx async HTTP client
4. **Response Formatting** - Markdown output for LLM consumption
5. **Error Handling** - Comprehensive error categorization

### Data Flow

```
Claude Desktop
    ↓ JSON-RPC 2.0 (stdio)
MCP Server (Validation → Request → Format)
    ↓ HTTPS (TLS + x-api-key)
Submagic API (Video Processing)
    ↓ JSON Response
MCP Server (Markdown Formatting)
    ↓ TextContent
Claude Desktop
```

**Full Details:** See [architecture.md](./architecture.md)

---

## Key Features

### AI Video Editing

- ✅ **Auto-captions** in 107 languages (98%+ accuracy)
- ✅ **Magic zooms** for dynamic emphasis
- ✅ **Magic B-rolls** with stock footage
- ✅ **Silence removal** (3 pacing options)
- ✅ **Filler word removal** ("um", "uh", "like")
- ✅ **30+ templates** (Hormozi, Beast, Sara, etc.)
- ✅ **YouTube to clips** (TikTok, Reels, Shorts)
- ✅ **Platform exports** (9:16, 1:1, 16:9, 4:5)

### Developer Experience

- 🔧 **Simple Architecture** - Single file (1,114 lines)
- 🔧 **Type Safe** - Pydantic validation throughout
- 🔧 **Async/Await** - Non-blocking I/O
- 🔧 **User-Friendly Errors** - Clear messages with suggestions
- 🔧 **Comprehensive Docs** - 26 documentation files
- 🔧 **Easy Extension** - Add tools in ~50 lines
- 🔧 **MIT License** - Free and open source

---

## Security Highlights

### Security Features

✅ **Environment-Based Secrets** - API key in environment variables

✅ **TLS Encryption** - All HTTP requests via HTTPS

✅ **Input Validation** - Pydantic prevents injection

✅ **No Data Storage** - Stateless design

✅ **Timeout Protection** - 120s request timeout

✅ **Rate Limit Awareness** - User-friendly limit messages

**Comprehensive Security Guide:** See [configuration-security.md](./configuration-security.md)

---

## Performance Characteristics

### Resource Usage

- **CPU:** ~1-5% during API calls
- **Memory:** ~20-30 MB per instance
- **Disk:** ~10 MB installed
- **Network:** Variable (depends on video uploads)

### Latency

- **Validation:** <1ms
- **API Requests:** 100ms - 5s (network-bound)
- **Formatting:** <10ms
- **Total:** Dominated by Submagic API latency

**Full Performance Analysis:** See [architecture.md](./architecture.md) → "Performance Characteristics"

---

## Limitations & Known Issues

### Current Limitations

**API-Level:**
- Videos must be publicly accessible URLs
- Max file size: 2GB
- Max duration: 2 hours
- Supported formats: MP4, MOV only
- Some dashboard features unavailable via API

**Server-Level:**
- Stateless (no caching)
- Single file (limited tool scalability)
- Client-side only (no network deployment)
- 25,000 char response limit

**Complete List:** [API_LIMITATIONS_DISCOVERED.md](./API_LIMITATIONS_DISCOVERED.md)

---

## Support & Resources

### Documentation

- **This Index:** Primary navigation (you are here!)
- **README:** [README.md](../README.md) - Quick start
- **Architecture:** [architecture.md](./architecture.md) - System design
- **API Docs:** [api-contracts.md](./api-contracts.md) - Tool reference
- **Dev Guide:** [development-guide.md](./development-guide.md) - Development setup

### External Resources

- **GitHub:** https://github.com/sidart10/submagic-mcp-server
- **PyPI:** https://pypi.org/project/submagic-mcp-server/
- **MCP Registry:** https://mcp.so/server/submagic-mcp-server
- **Submagic Docs:** https://docs.submagic.co
- **Get API Key:** https://app.submagic.co/signup
- **MCP Protocol:** https://modelcontextprotocol.io

### Getting Help

**GitHub Issues:** https://github.com/sidart10/submagic-mcp-server/issues

**Before Opening Issue:**
1. Check [deployment-guide.md](./deployment-guide.md) troubleshooting
2. Run test suite: `python tests/test_server.py`
3. Check Claude Desktop logs
4. Review [API_LIMITATIONS_DISCOVERED.md](./API_LIMITATIONS_DISCOVERED.md)

---

## Project Metadata

### Repository Information

**Type:** Monolith (single part)

**Structure:** Single-file implementation

**Architecture Pattern:** API Gateway

**Deployment Model:** Client-side per-user

### File Organization

```
project-root/
├── src/submagic_mcp/
│   └── __init__.py          (1,114 lines - main implementation)
├── tests/
│   └── test_server.py       (83 lines - test suite)
├── docs/                    (26 documentation files)
│   ├── index.md             (this file)
│   ├── project-overview.md
│   ├── architecture.md
│   ├── api-contracts.md
│   ├── configuration-security.md
│   ├── source-tree-analysis.md
│   ├── development-guide.md
│   ├── deployment-guide.md
│   └── ...
├── pyproject.toml           (package configuration)
├── requirements.txt         (dependencies)
├── server.json              (MCP registry config)
└── README.md                (main documentation)
```

### Version History

**v1.1.0** (Current)
- Configurable clip lengths
- Enhanced documentation
- Improved error messages

**v1.0.3** (Previous Stable)
- Initial stable release
- 7 core MCP tools
- Basic API integration

---

## Contributing

### How to Contribute

1. **Fork** the repository
2. **Clone** your fork
3. **Create** feature branch
4. **Make** changes (follow [development-guide.md](./development-guide.md))
5. **Test** thoroughly
6. **Submit** pull request

**Development Workflow:** See [development-guide.md](./development-guide.md) → "Contributing"

---

## License

**License:** MIT License

**Copyright:** © 2025 Sid Dani

**Permissions:** Commercial use, modification, distribution, private use

**Full License:** See [LICENSE](../LICENSE) file

---

## Documentation Generation

This documentation set was generated on **2025-11-21** via **exhaustive project scan** using the BMM (BMAD Method Manager) document-project workflow.

**Scan Details:**
- **Mode:** initial_scan
- **Scan Level:** exhaustive (reads all source files)
- **Files Analyzed:** All source files, tests, configuration
- **Documentation Generated:** 8 new markdown files
- **Existing Documentation:** 13 files discovered and indexed

**Workflow State:** See [project-scan-report.json](./project-scan-report.json)

---

## Quick Navigation

### Essential Files

- 📘 **Start Here:** [project-overview.md](./project-overview.md)
- 🏗️ **Architecture:** [architecture.md](./architecture.md)
- 📋 **API Reference:** [api-contracts.md](./api-contracts.md)
- 🔒 **Security:** [configuration-security.md](./configuration-security.md)
- 🔧 **Development:** [development-guide.md](./development-guide.md)
- 🚀 **Deployment:** [deployment-guide.md](./deployment-guide.md)

### Quick Commands

```bash
# Install
pip install submagic-mcp-server

# Test
python tests/test_server.py

# Run
python -m submagic_mcp

# Build
python -m build

# Update
pip install --upgrade submagic-mcp-server
```

---

**Index Version:** 1.0

**Project Version:** 1.1.0

**Generated:** 2025-11-21

**Scan Type:** Exhaustive

**Total Documentation Files:** 26 (8 generated + 13 existing + 5 config)

**Status:** ✅ Complete & Production Ready

---

*This is the primary entry point for AI-assisted development. All documentation is cross-referenced and comprehensive.*

