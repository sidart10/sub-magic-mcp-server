# 2025-11-sub-magic-mcp-server - Product Requirements Document

**Author:** Sid
**Date:** 2025-11-22
**Version:** 1.0

---

## Executive Summary

This PRD defines the integration of Submagic MCP Server into the Composio platform as a native toolkit, enabling Submagic's 7 AI-powered video editing tools to work seamlessly within an existing Composio/Rube MCP ecosystem. The project eliminates the need for manual per-client configuration by making Submagic "just another tool" in a unified, Composio-powered multi-agent workflow.

**Context:** This is a technical enhancement project for an existing production MCP server (v1.1.0) that currently requires manual configuration in each LLM client. The goal is to migrate from standalone FastMCP architecture to Composio SDK integration, enabling centralized management through an already-working Rube MCP connection.

**Current State:** Submagic MCP Server works well but requires separate .env configuration and manual setup in Claude Desktop config files. Other tools in the workflow are already managed through Composio/Rube and work seamlessly.

**Desired State:** Submagic appears alongside 500+ other Composio tools in Rube MCP, accessible from Claude Desktop and Claude Code without any client-side configuration changes.

### What Makes This Special

**The Unification Play**

This isn't about building new capabilities - Submagic's 7 tools already work perfectly. This is about **eliminating friction** and achieving **workflow parity**.

Right now, Submagic is the outlier. Rube MCP already delivers the "configure once, use everywhere" experience for hundreds of other tools. This integration brings Submagic into that unified world.

**Why this matters to Sid:**
- **Mental Model Consistency:** Every tool works the same way - no special cases to remember
- **Auth Simplification:** API keys managed in one place (Composio dashboard) instead of scattered .env files
- **Workflow Composition:** Enables chaining Submagic video operations with other Composio tools (Slack, Gmail, etc.) in natural language prompts
- **Zero Client Config:** Adding new LLM clients in the future (if needed) requires zero Submagic-specific setup

**The compelling moment:** When creating a video and posting about it becomes a single prompt: "Create a video from this URL with Hormozi style captions, then draft a LinkedIn post about it" - with both tools (Submagic + LinkedIn) coming from the same Composio ecosystem.

---

## Project Classification

**Technical Type:** developer_tool (SDK/Integration layer)
**Domain:** general (software tooling)
**Complexity:** low

This is a **refactoring and integration project** rather than net-new product development. The core capabilities exist and work well. The challenge is architectural migration: moving from standalone FastMCP to Composio SDK while maintaining 100% feature parity.

**Project Nature:**
- **Type:** Integration/migration project
- **Existing Assets:** Production MCP server (1,114 lines), 7 working tools, comprehensive documentation
- **Technical Scope:** SDK swap, auth delegation, deployment model change
- **User Impact:** Improved DX through unified tool management

**Why "developer_tool":**
This project creates infrastructure that enables better workflows for technical users (like Sid) who orchestrate multiple AI agents and tools. The "user interface" is conversational prompts to LLMs, and the "product" is seamless tool availability across contexts.

**Domain Context:**
General software domain with no specialized regulatory requirements. Standard software practices apply. Integration work follows Composio's documented patterns for custom toolkit creation.

---

{{vision_alignment}}

{{project_classification}}

{{project_type}}

{{domain_type}}

{{complexity_level}}

{{product_differentiator}}

{{product_brief_path}}

{{domain_brief_path}}

{{research_documents}}

---

## Success Criteria

### What "Done" Looks Like

**Day-One Success (Deployment Validation):**
- Submagic toolkit successfully appears in Composio dashboard
- All 7 tools are listed and callable via Rube MCP
- Claude Desktop can discover and execute `submagic_list_languages` without any client-side Submagic configuration
- Authentication works: API key stored in Composio, not in local .env files
- Original claude_desktop_config.json Submagic entries can be deleted without breaking functionality

**Ongoing Success (Real-World Usage):**
- **Workflow Parity:** Submagic tools work identically in Claude Desktop and Claude Code via the same Rube MCP connection
- **Zero Maintenance:** 2+ weeks pass without needing to touch any Submagic configuration
- **API Key Updates:** When Submagic API key changes, updating it once in Composio dashboard makes it work everywhere instantly
- **Execution Reliability:** 100% success rate for tool calls via Composio proxy (no new failure modes introduced)
- **Mental Model:** Submagic becomes indistinguishable from other Composio tools - no special treatment needed

**Validation Success (The Proof):**
- **Workflow Composition:** Successfully chain Submagic with another Composio tool in a single prompt (e.g., "Create video → post to Slack")
- **Documentation Cleanup:** README reflects Composio as the primary integration method, standalone mode becomes "legacy/advanced"
- **Cognitive Load:** No longer remember/care about Submagic's implementation details - it "just works" like everything else in Rube
- **Time Savings:** Comparing before/after, estimated 15+ minutes saved per new LLM client setup (future-proofing)

### Personal Success Metrics

These are the tangible measures that prove this integration delivers value to YOUR workflow:

1. **Configuration Elimination**
   - **Before:** N separate config files (1 per LLM client) each with Submagic-specific setup
   - **After:** 0 client-specific configs - Rube MCP handles everything
   - **Measure:** Complete removal of Submagic entries from claude_desktop_config.json

2. **Unified Tool Discovery**
   - **Before:** Mental tracking of "which tools work where"
   - **After:** Rube MCP shows all available tools (Submagic + 500 others) in one view
   - **Measure:** Single source of truth for tool availability

3. **Auth Simplification**
   - **Before:** .env file management, copying API keys to multiple configs
   - **After:** One-time connection via Composio auth link
   - **Measure:** API key exists only in Composio dashboard, nowhere in local filesystem

4. **Workflow Enablement**
   - **Before:** Submagic isolated, can't chain with other tools easily
   - **After:** Natural language prompts can combine Submagic + other Composio tools
   - **Measure:** At least 1 real multi-tool workflow executed successfully

### Anti-Metrics (What We're NOT Optimizing For)

To keep scope tight and focused on YOUR needs:

- ❌ Public marketplace adoption (nice if it happens, not the goal)
- ❌ Multi-user/team features (just you for now)
- ❌ Performance optimization beyond "works reliably" (no latency requirements)
- ❌ Supporting every possible LLM client (just Claude Desktop + Claude Code)
- ❌ New Submagic features (100% feature parity with existing 7 tools is enough)

---

## Product Scope

### MVP - Minimum Viable Product

**Core Principle:** Make Submagic work seamlessly in YOUR existing Rube MCP setup. Nothing more, nothing less.

**Must-Have Features:**

**1. Composio Integration Layer**
- Refactor existing 7 tools to use Composio SDK instead of FastMCP
- Implement Composio toolkit interface (`@action` decorators)
- Map all existing tool functionality 1:1 - zero feature loss
- Tools: `list_languages`, `list_templates`, `create_project`, `get_project`, `update_project`, `export_project`, `create_magic_clips`

**2. Managed Authentication**
- Remove .env file dependency for API key storage
- Implement Composio Auth Config for API key management
- Generate auth connection link for initial setup
- API key stored securely in Composio, retrieved at runtime
- Support key rotation through Composio dashboard

**3. Deployment to Composio**
- Deploy refactored server to Composio infrastructure (or compatible hosting)
- Enable HTTP Streamable transport (required for Rube MCP connectivity)
- Generate unique MCP server URL for your Composio account
- Verify toolkit appears in Composio dashboard

**4. Rube MCP Connectivity**
- Verify all 7 tools discoverable via existing Rube MCP connection
- Test execution in Claude Desktop (already connected to Rube)
- Test execution in Claude Code (already connected to Rube)
- Confirm: No client-side Submagic configuration needed

**5. Feature Parity Validation**
- Each tool produces identical output to standalone version
- All input parameters supported (enums, arrays, optional fields)
- Error handling maintains same quality (user-friendly messages)
- Rate limiting behavior unchanged from Submagic API perspective

**MVP Success Gate:**
✅ You can delete Submagic entries from claude_desktop_config.json, restart Claude, and `submagic_create_project` still works via Rube MCP.

**Explicitly OUT of MVP Scope:**
- ❌ Migration guide for other users (you're the only user)
- ❌ Public marketplace listing (can happen later organically)
- ❌ Multi-user/team features (just you)
- ❌ New Submagic features beyond existing 7 tools
- ❌ Standalone FastMCP mode support (full migration to Composio)
- ❌ Performance optimization (unless blocking issues found)
- ❌ Supporting LLM clients beyond Claude Desktop + Code

### Growth Features (Post-MVP)

**These enhance the integration AFTER basic functionality works:**

**1. Workflow Composition**
- Cross-tool workflows combining Submagic + other Composio tools
- Example: "Create video with Submagic → Post to Slack with link"
- Example: "Process YouTube video → Draft LinkedIn post about it"
- Requires: Understanding Composio's workflow/automation features

**2. Execution Observability**
- Leverage Composio's built-in execution tracing
- View tool execution logs in Composio dashboard
- Debug failures without checking Claude logs
- Track usage patterns (how often each tool is called)

**3. Smart Context Memory**
- Remember previous video project settings
- Auto-suggest templates based on past usage
- Cache language/template lists to reduce API calls
- Requires: Composio's state management features (if available)

**4. Error Recovery**
- Better handling of Submagic API rate limits
- Retry logic for transient failures
- Graceful degradation if Submagic is down
- User-friendly error messages via Composio error formatting

**5. Documentation Updates**
- README reflects Composio as primary integration method
- Add "Quick Start with Composio" section
- Standalone mode becomes "Advanced: Self-Hosted" section
- Migration notes (if others ask how to switch)

**Growth Priority:** Only tackle these if MVP usage reveals they'd genuinely improve YOUR workflow.

### Vision (Future)

**Long-term enhancements if the integration proves valuable:**

**1. Advanced Automation**
- Webhook triggers: "When video processing completes, notify me in Slack"
- Scheduled jobs: "Process all videos from this YouTube playlist"
- Conditional logic: "If video > 10 min, create 3 clips, else create 1"

**2. Batch Operations**
- Process multiple videos in parallel
- Bulk template application
- Queue management for long-running jobs

**3. Team/Organization Support**
- If you ever work with others: shared Submagic access via Composio orgs
- Role-based access: some users can only create projects, others can export
- Usage tracking per team member

**4. Public Marketplace Presence**
- Featured listing in Composio's integration directory
- Usage analytics (how many people adopt it)
- Community feedback loop for feature requests

**5. Enhanced Integrations**
- Direct file upload (currently requires public URLs)
- Integration with cloud storage (Dropbox, Drive, S3)
- Output delivery to specific destinations

**Vision Caveat:** These are possibilities, not commitments. Only pursue if MVP proves the core integration model works well for YOUR daily workflow and others express interest.

---

{{domain_considerations}}

---

{{innovation_patterns}}

{{validation_approach}}

---

## developer_tool Specific Requirements

### Integration Architecture

**Current State (Standalone FastMCP):**
- **Framework:** FastMCP 1.0.0+
- **Transport:** stdio (JSON-RPC over standard input/output)
- **Authentication:** Local .env file with `SUBMAGIC_API_KEY`
- **Deployment:** User's machine, invoked by Claude Desktop via config
- **Code Structure:** Single file (1,114 lines) in `src/submagic_mcp/__init__.py`
- **Validation:** Pydantic 2.0+ models (5 models for 7 tools)
- **Dependencies:** httpx, pydantic, fastmcp, python-dotenv

**Target State (Composio Integration):**
- **Framework:** Composio Python SDK (`pip install composio`)
- **Transport:** HTTP Streamable (required for Rube MCP connectivity)
- **Authentication:** Composio Auth Config (API key managed in Composio dashboard)
- **Deployment:** TBD - see research requirements below
- **Code Structure:** Refactor to Composio toolkit pattern (using `@action` decorators)
- **Validation:** Pydantic compatibility TBD - see research requirements
- **Dependencies:** composio-core, httpx, pydantic (TBD on version requirements)

### Technical Research Requirements

**CRITICAL: These questions must be answered before implementation begins:**

**1. Composio Hosting for Custom MCP Servers** ⚠️ RESEARCH NEEDED
- **Question:** Does Composio provide infrastructure to host custom MCP servers?
- **Context:** Rube MCP works great for Sid's existing tools. Can custom toolkits be deployed on Composio's infrastructure, or must they be self-hosted with a tunnel?
- **Options to investigate:**
  - A) Composio Hosted: Submit toolkit code → Composio deploys/hosts → generates MCP server URL
  - B) Self-Hosted with Tunnel: Deploy on own server → use ngrok/cloudflare tunnel → register URL with Composio
  - C) Hybrid: Composio provides base infrastructure, custom code runs as plugins
- **Impact:** Deployment complexity, maintenance burden, reliability model
- **Research Sources:** Composio docs, Composio Discord/community, example custom toolkits

**2. Pydantic Validation in Composio SDK** ⚠️ RESEARCH NEEDED
- **Question:** Does Composio SDK support Pydantic models for input validation?
- **Context:** Current Submagic tools use Pydantic 2.0+ models extensively for type safety
- **Need to verify:**
  - Can Composio `@action` decorators use Pydantic models as input parameters?
  - Does Composio have its own validation layer that conflicts/replaces Pydantic?
  - Are complex types supported (enums, arrays, optional fields with defaults)?
- **Example from current code:**
  ```python
  class CreateProjectInput(BaseModel):
      video_url: str
      language: str
      template_id: Optional[str] = None
      # ... 10+ more fields with validation
  ```
- **Impact:** May need to refactor validation layer if Composio has different patterns
- **Research Sources:** Composio SDK docs, example toolkit implementations, GitHub issues

**3. Tool Definition Migration Pattern** ⚠️ RESEARCH NEEDED
- **Question:** What's the exact pattern for converting FastMCP tools to Composio actions?
- **Current pattern (FastMCP):**
  ```python
  @mcp.tool()
  async def submagic_list_languages() -> str:
      # implementation
  ```
- **Expected pattern (Composio):**
  ```python
  @action(toolname="submagic_list_languages")
  def list_languages(self) -> ActionResponse:
      # implementation
  ```
- **Need to verify:**
  - Async/await support in Composio actions
  - Return type requirements (ActionResponse vs raw data)
  - Error handling patterns
  - Markdown formatting for LLM consumption
- **Research Sources:** Composio SDK GitHub, toolkit examples, API reference

**4. Authentication Flow** ⚠️ RESEARCH NEEDED
- **Question:** How does Composio Auth Config work for custom API keys?
- **Need to understand:**
  - How to define "Submagic API Key" as a required auth parameter
  - User flow: Does Composio generate an auth link? Manual input? OAuth-style?
  - How code retrieves API key at runtime (environment variable? SDK method?)
  - Key rotation: What happens when user updates key in Composio dashboard?
- **Current pattern:**
  ```python
  api_key = os.getenv("SUBMAGIC_API_KEY")
  ```
- **Expected pattern:**
  ```python
  api_key = self.get_auth_config("api_key")  # ???
  ```
- **Research Sources:** Composio auth documentation, custom toolkit auth examples

**5. HTTP Streamable Transport** ⚠️ RESEARCH NEEDED
- **Question:** How to implement HTTP Streamable transport for MCP server?
- **Context:** Rube MCP requires HTTP Streamable (not stdio) to connect to remote servers
- **Need to understand:**
  - Does Composio SDK automatically handle this, or is custom implementation needed?
  - Server startup/shutdown patterns
  - Port configuration (if self-hosted)
  - URL format expected by Rube MCP
- **Research Sources:** MCP protocol docs, Composio deployment guides, Rube MCP setup docs

**6. Rate Limiting & Proxying** ⚠️ RESEARCH NEEDED
- **Question:** Does Composio proxy affect Submagic API rate limits?
- **Context:** Submagic API has tool-specific rate limits (100-1000 req/hour)
- **Need to verify:**
  - Does Composio's proxy introduce additional latency/overhead?
  - Are Submagic's rate limit headers preserved/visible?
  - How to handle rate limit errors gracefully via Composio
- **Impact:** Error handling, user experience during rate limit scenarios
- **Research Sources:** Composio network architecture docs, rate limit handling examples

### Technical Assumptions (To Be Validated)

These are working assumptions that research must confirm or refute:

1. **Assumption:** Composio SDK is compatible with Python 3.8+ (current Submagic requirement)
   - **Validate:** Check Composio SDK Python version requirements

2. **Assumption:** All 7 existing Submagic tools can be represented as Composio actions
   - **Validate:** Review Composio action limitations (parameter types, return types, complexity)

3. **Assumption:** Composio supports returning Markdown-formatted strings (current output format)
   - **Validate:** Check if Composio has preferred output formats for LLM consumption

4. **Assumption:** Existing httpx async client can be used within Composio actions
   - **Validate:** Check if Composio actions support async external API calls

5. **Assumption:** Refactoring can maintain <2000 lines of code (reasonable maintainability)
   - **Validate:** Review example Composio toolkits to estimate code structure

6. **Assumption:** No breaking changes to tool behavior from user perspective
   - **Validate:** Ensure Composio transport doesn't affect input/output contracts

### API Specification (Unchanged)

**Core Principle:** 100% API compatibility with standalone version. Users (Sid) should not notice ANY differences in tool behavior.

**7 Tools to Migrate:**

| Tool | Current Inputs | Current Outputs | Must Preserve |
|------|----------------|-----------------|---------------|
| `submagic_list_languages` | None | Markdown list of 107 languages | Exact format |
| `submagic_list_templates` | None | Markdown list of 30 templates | Exact format |
| `submagic_create_project` | 12 parameters (Pydantic) | Markdown with project_id | All parameters, validation |
| `submagic_get_project` | project_id (str) | Markdown with status/URL | Status polling behavior |
| `submagic_update_project` | project_id + settings | Success confirmation | All update capabilities |
| `submagic_export_project` | project_id + dimensions | Export confirmation | All export formats |
| `submagic_create_magic_clips` | youtube_url + config | Clips list with IDs | All clip configurations |

**Critical Compatibility Requirements:**
- Input validation must remain strict (prevent bad API calls)
- Error messages must remain user-friendly (no Composio jargon in user-facing errors)
- Output formatting must remain Markdown (optimized for LLM reading)
- Async behavior preserved (non-blocking API calls)
- Timeout behavior unchanged (120s request timeout)

### Deployment Model

**MVP Deployment Strategy:**

**Phase 1: Research & Prototype (Week 1)**
1. Answer all research questions above via Composio docs/community
2. Build proof-of-concept with 1 tool (`list_languages` - simplest)
3. Validate end-to-end flow: Code → Deployed → Visible in Rube → Callable from Claude
4. Document findings and adjust approach based on learnings

**Phase 2: Full Migration (Week 2)**
- Based on Phase 1 learnings, implement full 7-tool migration
- Follow proven deployment pattern from prototype
- Test each tool individually via Composio

**Phase 3: Integration Testing (Week 3)**
- Connect to Rube MCP in Claude Desktop
- Execute all 7 tools end-to-end
- Verify auth flow works (API key from Composio)
- Test error scenarios

**Phase 4: Cutover (Week 4)**
- Remove standalone Submagic from Claude config
- Use exclusively via Rube MCP
- Monitor for issues
- Document final setup

**Deployment Options (To Be Determined in Phase 1):**

**Option A: Composio Hosted (Preferred if Available)**
- Pros: Zero infrastructure management, automatic scaling, built-in monitoring
- Cons: Dependency on Composio platform, less control
- Setup: Submit code → Composio deploys → get MCP server URL

**Option B: Self-Hosted with Tunnel (Fallback)**
- Pros: Full control, can debug locally
- Cons: Must maintain server, tunnel service (ngrok/cloudflare), more moving parts
- Setup: Deploy to VPS → tunnel → register URL with Composio

**Decision Point:** Phase 1 research determines which option is viable.

---

{{ux_principles}}

{{key_interactions}}

---

## Functional Requirements

### Overview

These functional requirements define the complete capability set for the Submagic-Composio integration. Each requirement is testable and implementation-agnostic. Together, they ensure 100% feature parity with the standalone version while enabling Composio/Rube MCP connectivity.

**Organization:** Requirements are grouped by capability area, numbered sequentially (FR1, FR2, etc.).

**Coverage:** All capabilities from MVP scope, technical requirements, and success criteria are represented.

---

### Tool Discovery & Registration

**FR1:** The integration can register all 7 Submagic tools as Composio actions in a single toolkit
- Tools: list_languages, list_templates, create_project, get_project, update_project, export_project, create_magic_clips

**FR2:** The toolkit can be deployed to Composio infrastructure (or compatible hosting)

**FR3:** The toolkit appears in the user's Composio dashboard after deployment

**FR4:** All registered tools are discoverable via Rube MCP connection

**FR5:** Tools are visible in LLM clients connected to Rube MCP (Claude Desktop, Claude Code)

**FR6:** Tool metadata includes descriptions, parameter schemas, and usage examples

---

### Authentication & Authorization

**FR7:** The integration can define "Submagic API Key" as a required authentication parameter

**FR8:** Users can authenticate their Submagic account via Composio's auth mechanism

**FR9:** Authenticated API keys are stored securely in Composio's credential management system

**FR10:** The integration can retrieve the authenticated API key at runtime for Submagic API calls

**FR11:** Users can update their API key in Composio dashboard without code changes

**FR12:** API key changes propagate immediately to all LLM clients using Rube MCP

**FR13:** Invalid or missing API keys result in clear error messages directing users to authenticate

---

### Tool Execution - Core Functionality

**FR14:** Users can execute `submagic_list_languages` and receive a Markdown-formatted list of 107+ supported languages

**FR15:** Users can execute `submagic_list_templates` and receive a Markdown-formatted list of 30+ video templates

**FR16:** Users can execute `submagic_create_project` with all supported parameters (video_url, language, template_id, captions, zooms, b_rolls, silence_removal, filler_word_removal, ai_enhanced, min_clip_length, max_clip_length, output_dimensions)

**FR17:** `submagic_create_project` returns a project_id and status in Markdown format

**FR18:** Users can execute `submagic_get_project` with a project_id to check processing status

**FR19:** `submagic_get_project` returns current status, progress percentage, and download URL (when complete) in Markdown format

**FR20:** Users can execute `submagic_update_project` to modify project settings after creation

**FR21:** Users can execute `submagic_export_project` with custom dimensions to generate exports in different aspect ratios

**FR22:** Users can execute `submagic_create_magic_clips` with a YouTube URL to generate viral clips

**FR23:** All tools produce identical output format to standalone version (Markdown optimized for LLM consumption)

---

### Input Validation & Type Safety

**FR24:** All tool inputs are validated before making Submagic API calls

**FR25:** Required parameters are enforced (video_url, language, project_id, etc.)

**FR26:** Optional parameters have documented defaults

**FR27:** Enum types are validated (silence_removal: none/soft/aggressive, output_dimensions: 9:16/1:1/16:9/4:5)

**FR28:** String parameters are validated for format (URLs must be valid, language codes must exist)

**FR29:** Numeric parameters are validated for ranges (clip lengths must be positive integers)

**FR30:** Invalid inputs produce clear, actionable error messages before API calls

---

### Error Handling & Reliability

**FR31:** Network errors (timeouts, connection failures) are caught and reported clearly

**FR32:** Submagic API errors (rate limits, invalid requests) are translated to user-friendly messages

**FR33:** Rate limit errors include information about limits and when to retry

**FR34:** Authentication errors direct users to check their Composio API key configuration

**FR35:** Tool execution failures are logged in Composio dashboard for debugging

**FR36:** Transient failures do not crash the integration or disconnect from Rube MCP

**FR37:** Error messages exclude sensitive information (API keys, internal URLs)

---

### Performance & Async Behavior

**FR38:** All tool executions are non-blocking (async/await patterns)

**FR39:** Long-running API calls (video creation) do not block other tool executions

**FR40:** API request timeout is configured at 120 seconds (same as standalone version)

**FR41:** The integration handles concurrent tool calls from multiple LLM sessions

---

### API Compatibility & Parity

**FR42:** All existing tool capabilities from standalone version (v1.1.0) are preserved

**FR43:** No new limitations are introduced by the Composio integration layer

**FR44:** Submagic API rate limits behave identically (100-1000 requests/hour per tool)

**FR45:** Response formatting matches standalone version character-for-character (for same inputs)

**FR46:** Tool execution latency is within acceptable range (< 500ms overhead from Composio proxy)

---

### Deployment & Operations

**FR47:** The integration can be deployed via a documented process (code → Composio → accessible via Rube)

**FR48:** Deployment generates a unique MCP server URL for the user's Composio account

**FR49:** The MCP server uses HTTP Streamable transport (required for Rube connectivity)

**FR50:** The integration remains operational without manual intervention (no restarts needed)

**FR51:** Deployment can be updated with new code versions without breaking existing connections

---

### Configuration & Environment

**FR52:** No client-side configuration is required in LLM clients (Claude Desktop, Claude Code)

**FR53:** All configuration is managed through Composio dashboard

**FR54:** Environment variables are not required on user's local machine

**FR55:** The integration works identically across different user machines

---

### Migration & Compatibility

**FR56:** Users can migrate from standalone Submagic MCP to Composio integration

**FR57:** Migration involves: deploy to Composio, authenticate API key, remove standalone config

**FR58:** After migration, tool names and parameters remain identical (no retraining needed)

**FR59:** Standalone mode can be fully removed from user's setup (no dual-mode complexity)

---

### Observability & Debugging

**FR60:** Tool execution logs are visible in Composio dashboard

**FR61:** Failed tool calls show error messages and stack traces in dashboard

**FR62:** Users can verify toolkit status (active/inactive) via Composio

**FR63:** Users can test individual tools via Composio interface before using in LLM clients

---

### Summary Statistics

- **Total Functional Requirements:** 63
- **Capability Groups:** 11 (Discovery, Auth, Execution, Validation, Errors, Performance, Compatibility, Deployment, Configuration, Migration, Observability)
- **Must-Have for MVP:** All 63 (this is a migration project - anything less than 100% parity is a regression)
- **Tool Coverage:** 7 tools fully specified
- **Non-Negotiable:** FR42 (100% capability parity), FR52 (zero client config), FR12 (API key propagation)

---

### Completeness Validation

**Scope Coverage Check:**
- ✅ All MVP features represented (FRs 1-59)
- ✅ All 7 tools covered (FRs 14-22)
- ✅ Auth requirements covered (FRs 7-13)
- ✅ Deployment requirements covered (FRs 47-51)
- ✅ Success criteria mapped to FRs (FR52 = zero config, FR42 = parity)

**Capability Coverage Check:**
- ✅ Discovery: Tools visible in Rube (FRs 1-6)
- ✅ Authentication: API key via Composio (FRs 7-13)
- ✅ Execution: All 7 tools work (FRs 14-23)
- ✅ Validation: Input checking (FRs 24-30)
- ✅ Errors: Graceful handling (FRs 31-37)
- ✅ Performance: Async, non-blocking (FRs 38-41)
- ✅ Compatibility: 100% parity (FRs 42-46)
- ✅ Operations: Reliable deployment (FRs 47-51)
- ✅ Config: Zero client-side setup (FRs 52-55)
- ✅ Migration: Smooth transition (FRs 56-59)
- ✅ Debug: Observable execution (FRs 60-63)

**Altitude Check:**
- ✅ Each FR states WHAT capability exists (not HOW to implement)
- ✅ No implementation details (SDK patterns, code structure, etc.)
- ✅ No UI/UX specifics (this is a developer tool)
- ✅ Testable: Each FR can be verified as present or absent

**Downstream Usage:**
- Architecture team can design systems to support these 63 capabilities
- Dev team can implement each FR as a testable unit
- QA can verify each FR independently
- Documentation can list capabilities for users

---

## Non-Functional Requirements

### Overview

For this integration project, traditional NFR categories (scalability, accessibility, etc.) largely don't apply. The focus is on **performance parity**, **security**, and **integration reliability** - ensuring the Composio integration doesn't degrade the working standalone system.

**Guiding Principle:** Don't make things worse. If standalone works well, Composio version must too.

---

### Performance

**NFR-P1: Latency Overhead**
- **Requirement:** Composio proxy layer adds < 500ms overhead to tool execution
- **Rationale:** Current standalone version has ~100ms-5s latency (network-bound). Adding a proxy hop should not double this.
- **Measurement:** Compare average latency: standalone vs Composio for same tool call
- **Acceptance:** If overhead > 500ms, investigate optimization or caching strategies

**NFR-P2: Throughput**
- **Requirement:** Integration handles concurrent tool calls from multiple LLM sessions
- **Rationale:** Sid may have Claude Desktop and Claude Code open simultaneously
- **Measurement:** Execute 2+ tools in parallel without failures or blocking
- **Acceptance:** No degradation vs standalone's async behavior

**NFR-P3: Timeout Behavior**
- **Requirement:** Long-running operations (video creation) timeout at 120s, same as standalone
- **Rationale:** Submagic API can take minutes; don't wait indefinitely
- **Measurement:** Force timeout scenario and verify 120s limit respected
- **Acceptance:** Timeout triggers graceful error, doesn't crash integration

**NFR-P4: Resource Efficiency**
- **Requirement:** Integration does not introduce memory leaks or resource exhaustion
- **Rationale:** Will run continuously as part of Composio/Rube infrastructure
- **Measurement:** Monitor memory usage over 24-hour period
- **Acceptance:** Memory usage remains stable (< 100MB growth per day)

---

### Security

**NFR-S1: Credential Storage**
- **Requirement:** Submagic API key never stored in plain text on user's machine
- **Rationale:** Composio handles credential management; no .env files
- **Measurement:** File system search for API key after setup
- **Acceptance:** API key found only in Composio's encrypted storage

**NFR-S2: Transport Security**
- **Requirement:** All HTTP communication uses TLS 1.2+ encryption
- **Rationale:** Protecting API keys in transit to Submagic API
- **Measurement:** Network traffic inspection
- **Acceptance:** No unencrypted HTTP requests detected

**NFR-S3: Error Message Safety**
- **Requirement:** Error messages never expose API keys, tokens, or sensitive URLs
- **Rationale:** Errors may be visible in LLM chat history
- **Measurement:** Review all error message templates
- **Acceptance:** No sensitive data leakage in any error scenario

**NFR-S4: Dependency Security**
- **Requirement:** All dependencies (Composio SDK, httpx, etc.) are from trusted sources
- **Rationale:** Supply chain security
- **Measurement:** Verify package signatures, use official PyPI sources
- **Acceptance:** No warnings from `pip check` or security scanners

---

### Integration

**NFR-I1: Rube MCP Compatibility**
- **Requirement:** Integration works seamlessly with Rube MCP server (Sid's existing setup)
- **Rationale:** The whole point - join the unified tool ecosystem
- **Measurement:** Connect via Rube to Claude Desktop/Code, verify tools appear
- **Acceptance:** Zero configuration changes needed in Rube or Claude configs

**NFR-I2: Composio Platform Compatibility**
- **Requirement:** Integration follows Composio's toolkit patterns and conventions
- **Rationale:** Ensures supportability and future compatibility
- **Measurement:** Code review against Composio SDK documentation
- **Acceptance:** Passes Composio's validation (if they provide tooling)

**NFR-I3: Multi-Client Consistency**
- **Requirement:** Tool behavior identical across all LLM clients connected to Rube
- **Rationale:** No surprises switching from Claude Desktop to Claude Code
- **Measurement:** Execute same tool with same inputs from both clients
- **Acceptance:** Byte-for-byte identical outputs

**NFR-I4: Backward Compatibility**
- **Requirement:** Integration can coexist with standalone version during migration
- **Rationale:** Safe rollback if Composio version has issues
- **Measurement:** Run both versions simultaneously (different configs)
- **Acceptance:** No conflicts, both versions work independently

**NFR-I5: API Version Tolerance**
- **Requirement:** Integration handles Submagic API updates gracefully
- **Rationale:** Submagic may add new fields or change responses
- **Measurement:** Simulate API response with new/changed fields
- **Acceptance:** Unknown fields ignored, critical fields validated

**NFR-I6: Composio SDK Updates**
- **Requirement:** Integration can be updated to newer Composio SDK versions
- **Rationale:** Platform evolution - must be upgradable
- **Measurement:** Document dependency versions, test with SDK updates
- **Acceptance:** Clear migration path for major Composio SDK changes

---

### Reliability

**NFR-R1: Uptime**
- **Requirement:** Integration available 99%+ of the time (dependent on Composio/Submagic uptime)
- **Rationale:** Sid expects tools to work when needed
- **Measurement:** Track tool execution success rate over time
- **Acceptance:** Failures only when underlying services (Composio/Submagic) are down

**NFR-R2: Error Recovery**
- **Requirement:** Transient failures (network blips) don't require manual intervention
- **Rationale:** Developer tool should be resilient
- **Measurement:** Simulate network interruption, verify recovery
- **Acceptance:** Next tool call succeeds after transient failure resolves

**NFR-R3: State Management**
- **Requirement:** Integration is stateless (no local state corruption possible)
- **Rationale:** Simplifies reliability - no state to corrupt or recover
- **Measurement:** Verify no local databases, caches, or persistent state
- **Acceptance:** Integration can be restarted at any time without data loss

---

### Maintainability

**NFR-M1: Code Clarity**
- **Requirement:** Code structure is clear enough to modify 6 months later
- **Rationale:** Sid may need to add new Submagic tools or update existing ones
- **Measurement:** Code review for comments, structure, naming
- **Acceptance:** Adding a new tool requires < 100 lines and < 30 minutes

**NFR-M2: Documentation**
- **Requirement:** Setup and troubleshooting documented for future reference
- **Rationale:** Sid may forget details months later
- **Measurement:** Can a future Sid follow docs to recreate setup?
- **Acceptance:** README includes: deployment steps, auth setup, troubleshooting

**NFR-M3: Debugging**
- **Requirement:** Failures can be diagnosed via Composio dashboard logs
- **Rationale:** No local access to server logs if Composio-hosted
- **Measurement:** Force error, verify useful logs in dashboard
- **Acceptance:** Error message + stack trace visible in Composio within 1 minute

---

### Compatibility

**NFR-C1: Python Version**
- **Requirement:** Works with Python 3.8+ (same as standalone version)
- **Rationale:** No reason to increase minimum version
- **Measurement:** Test on Python 3.8, 3.9, 3.10, 3.11+
- **Acceptance:** All versions supported by Composio SDK work

**NFR-C2: Operating System**
- **Requirement:** Deployment-agnostic (works on any OS if Composio-hosted, or Linux/macOS if self-hosted)
- **Rationale:** Sid uses macOS, but Composio infrastructure may differ
- **Measurement:** N/A if Composio-hosted; test on target OS if self-hosted
- **Acceptance:** Runs reliably on deployment target

---

### NFR Summary

**Total NFRs:** 20 across 6 categories

**Critical NFRs (Must Validate Before Launch):**
- **NFR-P1:** Latency overhead < 500ms
- **NFR-S1:** API key never in plain text locally
- **NFR-I1:** Works seamlessly with Rube MCP
- **NFR-I3:** Consistent behavior across LLM clients
- **NFR-R3:** Stateless design

**Categories Explicitly Excluded:**
- ❌ **Scalability:** Single-user system, no load requirements
- ❌ **Accessibility:** No UI, no WCAG requirements
- ❌ **Localization:** English-only (Submagic API is English)
- ❌ **Browser Compatibility:** Not a web app
- ❌ **Mobile Support:** Not applicable

**Validation Approach:**
Most NFRs will be validated during Phase 3 (Integration Testing) of the deployment strategy. Performance NFRs (P1-P4) require measurement and comparison against standalone baseline.

---

## PRD Summary

### What We've Captured

This PRD defines the complete requirements for integrating Submagic MCP Server with Composio's platform, enabling seamless tool access via Rube MCP across multiple LLM clients.

**The Vision:**
Transform Submagic from a manually-configured standalone tool into "just another toolkit" in your unified Composio-powered ecosystem. No more special cases, no more .env files, no more per-client configuration.

**The Scope:**
- **63 Functional Requirements** covering discovery, auth, execution, validation, errors, performance, compatibility, deployment, configuration, migration, and observability
- **20 Non-Functional Requirements** focused on performance parity, security, integration reliability, and maintainability
- **7 Tools** migrated with 100% feature parity from standalone v1.1.0
- **Zero Client Config** - works via existing Rube MCP connection in Claude Desktop and Claude Code

**The Success Criteria:**
- Day-One: Tools visible in Composio dashboard and executable via Rube
- Ongoing: 2+ weeks without touching any Submagic configuration
- Validation: Successfully chain Submagic with other Composio tools in natural language prompts

**Critical Path:**
Week 1: Research + Prototype → Week 2: Full Migration → Week 3: Integration Testing → Week 4: Cutover

### Key Strengths of This PRD

**1. Clarity of Purpose**
This isn't about building new capabilities - it's about eliminating friction in YOUR workflow. Every requirement traces back to the core problem: "Submagic is the outlier in an otherwise unified tool ecosystem."

**2. Ruthless Scope Control**
MVP is tightly focused on making it work for you. No public marketplace, no multi-user, no performance optimization beyond "works reliably." Growth and Vision features are conditional on MVP proving valuable.

**3. Research-Driven**
6 critical research questions documented before implementation begins. You won't waste time coding based on assumptions - validate first, then build.

**4. Testable Requirements**
All 63 FRs and 20 NFRs are measurable. You'll know definitively when this integration works.

**5. Feature Parity Contract**
100% compatibility with standalone version (FR42) ensures no regression. If standalone works, Composio version must too.

### What Makes This Integration Special

**The Unification Play:**
Submagic stops being a special snowflake and becomes a first-class citizen in your Composio ecosystem. Same discovery, same auth patterns, same execution model as 500+ other tools.

**The Workflow Unlock:**
Multi-tool prompts become natural: "Create this video and draft a LinkedIn post about it" - both tools execute from the same unified system. No context switching, no configuration checking.

**The Mental Model Win:**
You forget Submagic ever required special setup. It just works, everywhere, all the time. That's the ultimate success metric - when you stop thinking about it.

---

_This PRD captures the essence of 2025-11-sub-magic-mcp-server - **bringing Submagic into workflow parity with your existing Composio-powered tool ecosystem, eliminating the last remaining configuration outlier**._

_Created through collaborative discovery between Sid and AI facilitator._

