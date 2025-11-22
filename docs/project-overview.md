# Project Overview - Submagic MCP Server

## Project Summary

**Name:** Submagic MCP Server

**Package:** `submagic-mcp-server` (PyPI)

**Version:** 1.1.0

**License:** MIT

**Author:** Sid Dani (@sidart10)

**Repository:** https://github.com/sidart10/submagic-mcp-server

---

## Purpose

The Submagic MCP Server enables AI agents like Claude to create, edit, and optimize videos using Submagic's AI-powered video editing platform. It implements the Model Context Protocol (MCP) to expose 7 tools for video operations including:

- **Auto-captions** in 107 languages with 98%+ accuracy
- **Magic zooms** for dynamic emphasis effects
- **Magic B-rolls** with automatic stock footage insertion
- **Silence removal** with customizable pacing
- **Filler word removal** ("um", "uh", "like")
- **YouTube to clips** conversion for viral short-form content
- **30+ professional templates** (Hormozi, Beast, Sara, etc.)

---

## Project Type & Structure

### Classification

**Project Type:** Backend Server / API Gateway

**Repository Structure:** Monolith

**Primary Language:** Python 3.8+

**Framework:** FastMCP (MCP SDK)

**Deployment:** Client-side per-user installation

### Technology Stack Summary

| Category | Technologies |
|----------|--------------|
| **Core** | Python 3.8+, FastMCP 1.0.0+ |
| **HTTP** | httpx 0.27.0+ (async client) |
| **Validation** | Pydantic 2.0.0+ |
| **Build** | setuptools, wheel, twine |
| **Testing** | Custom test suite (tests/test_server.py) |

---

## Quick Facts

### Lines of Code

| Type | Lines | Files |
|------|-------|-------|
| **Source Code** | 1,114 | 1 file (`src/submagic_mcp/__init__.py`) |
| **Tests** | 83 | 1 file (`tests/test_server.py`) |
| **Total LOC** | 1,197 | 2 files |

### MCP Tools

**7 Tools Exposed:**
1. `submagic_list_languages` - Get 107+ supported languages
2. `submagic_list_templates` - Get 30+ video templates
3. `submagic_create_project` - Create video with AI features
4. `submagic_get_project` - Check project status & get download URL
5. `submagic_update_project` - Adjust settings post-creation
6. `submagic_export_project` - Export with custom dimensions
7. `submagic_create_magic_clips` - Generate viral clips from YouTube

---

## Key Features

### For End Users

- ✅ **Simple Installation** - `pip install submagic-mcp-server`
- ✅ **Claude Desktop Integration** - Seamless MCP protocol support
- ✅ **No Server Setup** - Client-side installation only
- ✅ **Secure** - API key in environment variables
- ✅ **Comprehensive Validation** - Pydantic models prevent errors
- ✅ **User-Friendly Errors** - Clear messages with suggestions
- ✅ **Markdown Responses** - LLM-optimized formatting

### For Developers

- 🔧 **Simple Architecture** - Single-file implementation (easy to understand)
- 🔧 **Async/Await** - Non-blocking I/O throughout
- 🔧 **Type Safe** - Python type hints and Pydantic validation
- 🔧 **Extensible** - Easy to add new tools
- 🔧 **Well-Documented** - Comprehensive docs in `/docs` folder
- 🔧 **MIT License** - Free and open source

---

## Architecture Type

### Pattern: API Gateway

```
Claude Desktop
      ↓ (stdio MCP protocol)
Submagic MCP Server
      ↓ (HTTPS REST)
Submagic API (https://api.submagic.co/v1)
```

**Role:** Protocol translator and request proxy

**Responsibilities:**
- MCP ↔ REST protocol translation
- Input validation (Pydantic)
- Authentication (API key injection)
- Error handling & user-friendly messaging
- Response formatting (JSON → Markdown)

**Non-Responsibilities:**
- ❌ Video processing (delegated to Submagic)
- ❌ Data storage (stateless design)
- ❌ Business logic (simple proxy)

---

## Project Status

### Current State

**Status:** ✅ Production / Stable

**Latest Version:** 1.1.0 (Published to PyPI)

**MCP Registry:** ✅ Listed at https://mcp.so

**GitHub:** ✅ Public repository with documentation

### Recent Updates

**v1.1.0** (Current)
- Added configurable clip lengths for `create_magic_clips`
- Enhanced documentation
- Improved error messages

**v1.0.3** (Previous Stable)
- Initial stable release
- 7 core MCP tools
- Basic API integration

---

## Getting Started

### Prerequisites

- Python 3.8 or higher
- Claude Desktop installed
- Submagic API key (from https://app.submagic.co)

### Installation (5 Minutes)

1. **Install package:**
   ```bash
   pip install submagic-mcp-server
   ```

2. **Configure Claude Desktop:**
   
   Edit `~/.config/Claude/claude_desktop_config.json`:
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

3. **Restart Claude Desktop**

4. **Verify:**
   Ask Claude: "List available Submagic tools"

---

## Documentation

### Complete Documentation Set

Located in `/docs` folder:

#### **User Documentation**
- [README.md](../README.md) - Main project documentation
- [CLAUDE.md](CLAUDE.md) - Claude Desktop integration guide

#### **Technical Documentation**
- [architecture.md](architecture.md) - System architecture & design decisions
- [api-contracts.md](api-contracts.md) - Complete API reference for 7 tools
- [configuration-security.md](configuration-security.md) - Config & security guide
- [source-tree-analysis.md](source-tree-analysis.md) - Codebase structure analysis

#### **Developer Documentation**
- [development-guide.md](development-guide.md) - Local dev setup, testing, building
- [deployment-guide.md](deployment-guide.md) - Installation & deployment instructions

#### **Additional Resources**
- [API_LIMITATIONS_DISCOVERED.md](API_LIMITATIONS_DISCOVERED.md) - Known API limitations
- [submagic-api.md](submagic-api.md) - Submagic API reference
- [PROJECT_STATUS.md](PROJECT_STATUS.md) - Detailed project status
- [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) - Project structure overview

---

## Use Cases

### Primary Use Cases

1. **AI-Assisted Video Creation**
   - Claude creates videos based on natural language requests
   - Automatic captioning in user's language
   - Professional styling with templates

2. **Content Repurposing**
   - Convert YouTube videos to TikTok/Reels clips
   - AI selects most engaging moments
   - Platform-optimized exports (9:16, 1:1, etc.)

3. **Video Editing Automation**
   - Remove silence and filler words
   - Add dynamic zooms for emphasis
   - Insert B-roll footage automatically

4. **Multi-Language Subtitling**
   - Transcribe in 107 languages
   - High accuracy (98%+)
   - Custom dictionary support

### Example Workflows

**Workflow 1: Create Viral TikTok**
```
User: "Create a TikTok video from my demo.mp4 with Hormozi style captions"
Claude:
  1. Calls submagic_create_project(...)
  2. Polls submagic_get_project(...) until complete
  3. Calls submagic_export_project(...) for 9:16 format
  4. Returns download URL
```

**Workflow 2: YouTube to Clips**
```
User: "Turn this YouTube video into 30-second Instagram Reels"
Claude:
  1. Calls submagic_create_magic_clips(youtube_url, min=30, max=30)
  2. AI analyzes and generates multiple clips
  3. Returns project ID and clip details
```

---

## Community & Support

### GitHub

**Repository:** https://github.com/sidart10/submagic-mcp-server

**Issues:** Report bugs and request features

**Discussions:** Ask questions and share use cases

**Pull Requests:** Contributions welcome (see development-guide.md)

### External Resources

- **Submagic API Docs:** https://docs.submagic.co
- **Get API Key:** https://app.submagic.co/signup
- **MCP Protocol:** https://modelcontextprotocol.io
- **MCP Registry:** https://mcp.so

---

## Metrics & Statistics

### Package Statistics

**PyPI Package:** submagic-mcp-server

**Installation Command:** `pip install submagic-mcp-server`

**Package Size:** ~10 MB installed

**Dependencies:** 4 core (mcp, httpx, pydantic, python-dotenv)

### Project Metrics

**Files:** ~20 total (source, docs, config)

**Documentation Pages:** 12 markdown files

**Test Coverage:** Integration tests for 7 tools

**GitHub Stars:** (Check repository for current count)

---

## Comparison with Alternatives

### Submagic MCP Server vs. Direct API Usage

| Feature | MCP Server | Direct API |
|---------|-----------|------------|
| **Setup Complexity** | Low (pip install) | High (custom code) |
| **AI Integration** | Native (Claude) | Manual implementation |
| **Input Validation** | Automatic (Pydantic) | Manual validation |
| **Error Handling** | User-friendly | Raw API errors |
| **Documentation** | LLM-optimized | Developer-focused |
| **Protocol** | MCP (standard) | Custom REST |

**Recommendation:** Use MCP Server for AI agent integration, Direct API for custom applications

---

## Limitations

### Current Limitations

**API-Level:**
- Videos must be publicly accessible URLs
- Maximum file size: 2GB
- Maximum duration: 2 hours
- Supported formats: MP4, MOV only
- Some dashboard features not available via API

**Server-Level:**
- Stateless (no caching)
- Single file architecture (limited scalability)
- Client-side only (can't be deployed as network service)
- No request batching
- 25,000 character response limit (MCP protocol)

**See:** [API_LIMITATIONS_DISCOVERED.md](API_LIMITATIONS_DISCOVERED.md) for complete list

---

## Roadmap

### Planned Features

**Short-Term (v1.2.0):**
- [ ] Add more templates as they become available
- [ ] Improve error messages
- [ ] Add usage examples in docs
- [ ] Performance optimizations

**Medium-Term (v2.0.0):**
- [ ] Request caching layer (optional)
- [ ] Webhook server for async notifications
- [ ] Metrics collection
- [ ] Unit test coverage
- [ ] Code refactoring (multi-file structure)

**Long-Term:**
- [ ] Support for additional MCP transports (HTTP, SSE)
- [ ] Integration with other video platforms
- [ ] Advanced analytics
- [ ] Template customization

**Note:** Roadmap subject to change based on user feedback and Submagic API updates

---

## Contributing

### How to Contribute

1. **Report Issues** - Found a bug? Open an issue on GitHub
2. **Suggest Features** - Have an idea? Start a discussion
3. **Improve Docs** - Documentation PRs always welcome
4. **Add Tests** - Help improve test coverage
5. **Fix Bugs** - Submit PRs for bug fixes
6. **Add Tools** - Propose new Submagic API integrations

**See:** [development-guide.md](development-guide.md) for detailed contribution workflow

### Contributors

**Main Developer:** Sid Dani (@sidart10)

**Contributors:** (See GitHub for full list)

---

## License & Legal

**License:** MIT License

**Copyright:** © 2025 Sid Dani

**Permissions:**
- ✅ Commercial use
- ✅ Modification
- ✅ Distribution
- ✅ Private use

**Conditions:**
- Include license and copyright notice
- No liability or warranty

**Full License:** See [LICENSE](../LICENSE) file

---

## Contact

**Author:** Sid Dani

**Email:** sidart10@github.com

**GitHub:** @sidart10

**Issues:** https://github.com/sidart10/submagic-mcp-server/issues

**MCP Registry:** https://mcp.so/server/submagic-mcp-server

---

## Quick Links

### Essential Links

- 📦 **Install:** `pip install submagic-mcp-server`
- 📘 **Docs:** [/docs](.) folder
- 🐛 **Issues:** [GitHub Issues](https://github.com/sidart10/submagic-mcp-server/issues)
- 🔑 **API Key:** https://app.submagic.co/signup
- 📚 **Submagic Docs:** https://docs.submagic.co
- 🌐 **MCP Protocol:** https://modelcontextprotocol.io

### Quick Commands

```bash
# Install
pip install submagic-mcp-server

# Test
python tests/test_server.py

# Run
python -m submagic_mcp

# Update
pip install --upgrade submagic-mcp-server
```

---

**Document Version:** 1.0

**Project Version:** 1.1.0

**Last Updated:** 2025-11-21

**Status:** ✅ Production Ready

