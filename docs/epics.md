# 2025-11-sub-magic-mcp-server - Epic Breakdown

**Author:** Sid
**Date:** 2025-11-22
**Project Level:** Integration
**Target Scale:** Single-user, High-reliability

---

## Overview

This document provides the complete epic and story breakdown for 2025-11-sub-magic-mcp-server, decomposing the requirements from the [PRD](./prd.md) into implementable stories.

**Living Document Notice:** This is the initial version. It will be updated after UX Design and Architecture workflows add interaction and technical details to stories.

**Epics Summary:**

1. **Epic 1: Foundation & Composio Integration** - Establish the project structure, Composio SDK wrapper, and core infrastructure.
2. **Epic 2: Submagic Tool Implementation** - Implement the 7 Submagic tools using the Composio custom tool pattern.
3. **Epic 3: Authentication & Deployment** - Finalize the API key auth flow and deploy to Railway.

---

## Functional Requirements Inventory

- FR1: Register 7 tools as Composio actions
- FR2: Deploy toolkit to Composio infrastructure/hosting
- FR3: Toolkit appears in Composio dashboard
- FR4: Discoverable via Rube MCP
- FR5: Visible in LLM clients
- FR6: Tool metadata included
- FR7: Define API Key auth parameter
- FR8: Authenticate via Composio
- FR9: Secure API key storage
- FR10: Runtime key retrieval
- FR11: Dashboard key updates
- FR12: Immediate key propagation
- FR13: Auth error handling
- FR14-22: Specific tool execution (list_languages, create_project, etc.)
- FR23: Markdown output format
- FR24-30: Input validation
- FR31-37: Error handling & reliability
- FR38-41: Performance & Async
- FR42-46: API Parity
- FR47-51: Deployment operations
- FR52-55: Configuration & Environment
- FR56-59: Migration
- FR60-63: Observability

---

## FR Coverage Map

- **Epic 1 (Foundation):** FR2, FR6, FR24, FR31, FR38, FR40, FR47, FR50
- **Epic 2 (Tool Implementation):** FR1, FR14-23, FR25-30, FR32-33, FR36-37, FR39, FR41-46, FR60-61
- **Epic 3 (Auth & Deployment):** FR3-5, FR7-13, FR34, FR48-49, FR51-59, FR62-63

---

## Epic 1: Foundation & Composio Integration

**Goal:** Establish the technical foundation, project structure, and Composio SDK integration layer to support tool development.

### Story 1.1: Project Initialization & Dependencies
**As a** Developer,
**I want** to initialize the project with the correct structure and dependencies,
**So that** I have a stable environment for building Composio custom tools.

**Acceptance Criteria:**
**Given** a clean repository
**When** I run the setup commands
**Then** a `src/submagic_composio` directory structure is created
**And** `pyproject.toml` includes `composio-core`, `httpx`, `pydantic`
**And** a `Dockerfile` is present and builds successfully
**And** `railway.json` is configured for deployment

**Technical Notes:**
- Follow strict structure from `docs/architecture.md`
- Ensure Python 3.10+ compatibility

### Story 1.2: Core Application Entry Point
**As a** Developer,
**I want** to create the main `app.py` entry point using Composio SDK,
**So that** the server can start and register with the Composio platform.

**Acceptance Criteria:**
**Given** the `app.py` file
**When** I run it with a valid `COMPOSIO_API_KEY`
**Then** it initializes the Composio client
**And** it attempts to register an MCP server (even if empty initially)
**And** it keeps running (event loop)

**Technical Notes:**
- Implement `asyncio.get_event_loop().run_forever()` pattern
- Basic error handling for missing env vars

### Story 1.3: Shared Utilities & Base Client
**As a** Developer,
**I want** to implement the shared `SubmagicClient` wrapper and response formatting utilities,
**So that** individual tools can reuse code and maintain consistency.

**Acceptance Criteria:**
**Given** the `client/submagic_api.py` file
**When** I instantiate `SubmagicClient`
**Then** it provides an async `httpx` client
**And** it includes the standard `format_markdown_response` utility
**And** it defines `SubmagicAPIError` for consistent error handling

**Technical Notes:**
- Port existing logic from standalone `submagic_mcp/__init__.py`
- Ensure 120s timeout default

---

## Epic 2: Submagic Tool Implementation

**Goal:** Migrate all 7 Submagic tools to the Composio "Custom Tool" pattern with 100% feature parity.

### Story 2.1: Information Tools (Languages & Templates)
**As a** User,
**I want** to query available languages and templates,
**So that** I know what options to use for my video projects.

**Acceptance Criteria:**
**Given** the `list_languages` and `list_templates` tools
**When** I execute them via Composio SDK
**Then** they call the Submagic API
**And** return a Markdown-formatted list identical to the standalone version
**And** `auth_credentials` are correctly used

**Technical Notes:**
- Implement `tools/list_languages.py` and `tools/list_templates.py`
- Use `@composio.tools.custom_tool` decorator

### Story 2.2: Project Management Tools (Create, Get, Update)
**As a** User,
**I want** to create, check, and update video projects,
**So that** I can manage the core video generation workflow.

**Acceptance Criteria:**
**Given** `create_project`, `get_project`, `update_project` tools
**When** I execute them with valid inputs
**Then** `create_project` accepts all 12 parameters (Pydantic validated)
**And** `get_project` returns status/progress
**And** `update_project` modifies settings
**And** all inputs/outputs match standalone parity

**Technical Notes:**
- Strictly reuse Pydantic models from standalone
- Ensure optional fields work correctly

### Story 2.3: Advanced Tools (Export & Magic Clips)
**As a** User,
**I want** to export projects and generate clips from YouTube,
**So that** I can finalize my content creation.

**Acceptance Criteria:**
**Given** `export_project` and `create_magic_clips` tools
**When** I execute them
**Then** `export_project` handles dimension enums correctly
**And** `create_magic_clips` accepts YouTube URLs
**And** error handling catches invalid URLs/formats

**Technical Notes:**
- Validate enum constraints (e.g., "9:16", "1:1")

---

## Epic 3: Authentication & Deployment

**Goal:** Enable secure, managed authentication and deploy the production-ready server.

### Story 3.1: Auth Config Setup
**As a** Developer,
**I want** to define the Composio Auth Config for Submagic,
**So that** users can securely input their API keys.

**Acceptance Criteria:**
**Given** the auth setup script
**When** I run it once
**Then** it creates a "submagic" toolkit config in Composio
**And** it specifies `API_KEY` scheme with a required `api_key` field
**And** I can retrieve the `auth_config_id`

**Technical Notes:**
- This is a one-time setup script, not part of the main app loop

### Story 3.2: User Connection Flow
**As a** User,
**I want** to connect my Submagic account via Composio,
**So that** I don't need to manage .env files locally.

**Acceptance Criteria:**
**Given** the `auth_config_id` from Story 3.1
**When** I initiate a connection for user "sid"
**Then** I can input my Submagic API key
**And** the connection status becomes `ACTIVE`
**And** tools can successfully retrieve this key at runtime

### Story 3.3: Production Deployment
**As a** User,
**I want** the server running continuously on Railway,
**So that** I can access it from any LLM client without local setup.

**Acceptance Criteria:**
**Given** the Dockerized application
**When** I deploy to Railway
**Then** the service starts successfully
**And** it logs the Rube MCP URL
**And** I can connect Claude Desktop to this URL
**And** tools are executable

---

## Summary

This breakdown delivers the complete migration in 3 logical phases:
1.  **Foundation**: Setting up the chassis.
2.  **Tools**: Installing the engine (the actual functionality).
3.  **Delivery**: Turning on the ignition (auth) and driving it (deployment).

This ensures we validate the architecture early (Epic 1) before grinding through the tool migration (Epic 2), and finally enabling the end-user workflow (Epic 3).

