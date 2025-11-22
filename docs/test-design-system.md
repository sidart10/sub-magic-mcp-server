# Test Design: Submagic-Composio Integration (System-Level)

**Date:** 2025-11-22
**Author:** Sid
**Status:** Draft
**Project:** 2025-11-sub-magic-mcp-server
**Scope:** Full system test design covering Epics 1-3

---

## Executive Summary

**Scope:** Comprehensive test design for Submagic MCP Server migration to Composio integration (Integration/Migration project)

**Risk Summary:**
- Total risks identified: 18
- High-priority risks (≥6): 5
- Critical categories: SEC (2), TECH (3), PERF (1), DATA (1), BUS (1), OPS (1)

**Coverage Summary:**
- P0 scenarios: 12 tests (24 hours)
- P1 scenarios: 18 tests (18 hours)
- P2 scenarios: 15 tests (7.5 hours)
- P3 scenarios: 8 tests (2 hours)
- **Total effort**: 51.5 hours (~6.5 days)

**Test Levels Distribution:**
- E2E: 8 tests (critical user journeys via Rube MCP)
- API/Integration: 28 tests (tool execution, Composio SDK interaction)
- Unit: 17 tests (validation, utilities, error handling)

---

## Risk Assessment

### High-Priority Risks (Score ≥6)

| Risk ID | Category | Description | Probability | Impact | Score | Mitigation | Owner | Timeline |
|---------|----------|-------------|-------------|--------|-------|------------|-------|----------|
| R-001 | SEC | API key exposure in logs/errors | 2 | 3 | 6 | Sanitize all log outputs, test error messages for key leakage | Dev | Sprint 1 |
| R-002 | TECH | Composio auth credential injection fails at runtime | 2 | 3 | 6 | Mock auth in tests, validate credential retrieval pattern | Dev | Sprint 1 |
| R-003 | TECH | Tool registration with Composio fails silently | 3 | 2 | 6 | Add health check endpoint, validate all 7 tools discoverable | Dev | Sprint 1 |
| R-004 | BUS | Feature parity break: tools behave differently than standalone | 3 | 3 | 9 | Contract tests comparing standalone vs Composio outputs | QA | Sprint 2 |
| R-005 | PERF | Composio proxy adds >500ms latency overhead | 2 | 3 | 6 | Benchmark tests comparing standalone vs Composio execution time | QA | Sprint 2 |

### Medium-Priority Risks (Score 4-5)

| Risk ID | Category | Description | Probability | Impact | Score | Mitigation | Owner |
|---------|----------|-------------|-------------|--------|-------|------------|-------|
| R-006 | TECH | Pydantic validation incompatibility with Composio SDK | 2 | 2 | 4 | Unit tests for all input models | Dev |
| R-007 | DATA | Railway deployment breaks on restart (tools not re-registered) | 2 | 2 | 4 | Integration tests for server restart/recovery | Dev |
| R-008 | OPS | Railway environment variables not loaded correctly | 2 | 2 | 4 | Deployment smoke tests | Ops |
| R-009 | TECH | Async httpx client conflicts with Composio's event loop | 1 | 3 | 3 | Integration tests for concurrent tool calls | Dev |
| R-010 | SEC | Submagic API rate limits not visible through Composio proxy | 1 | 2 | 2 | Test rate limit error propagation | Dev |

### Low-Priority Risks (Score 1-3)

| Risk ID | Category | Description | Probability | Impact | Score | Action |
|---------|----------|-------------|-------------|--------|-------|--------|
| R-011 | PERF | Memory leak in long-running Railway deployment | 1 | 2 | 2 | Monitor |
| R-012 | OPS | Dockerfile build fails on platform mismatch | 1 | 2 | 2 | Document |
| R-013 | DATA | Markdown formatting changes between versions | 1 | 1 | 1 | Document |
| R-014 | BUS | Error messages less user-friendly than standalone | 1 | 2 | 2 | Monitor |
| R-015 | TECH | Composio SDK version incompatibility with Python 3.10 | 1 | 2 | 2 | Document |
| R-016 | PERF | Network timeout during video creation (120s limit) | 2 | 1 | 2 | Monitor |
| R-017 | OPS | Railway cold start delay (>10s) | 1 | 1 | 1 | Document |
| R-018 | DATA | Tool metadata descriptions truncated in Rube MCP | 1 | 1 | 1 | Document |

### Risk Category Legend

- **TECH**: Technical/Architecture (integration failures, SDK incompatibility, tool registration)
- **SEC**: Security (API key exposure, credential management)
- **PERF**: Performance (latency overhead, timeout behavior)
- **DATA**: Data Integrity (tool output consistency, deployment state)
- **BUS**: Business Impact (feature parity, user experience)
- **OPS**: Operations (deployment, configuration, environment)

---

## Test Coverage Plan

### P0 (Critical) - Run on every commit

**Criteria**: Blocks core journey + High risk (≥6) + No workaround

| Requirement | Test Level | Risk Link | Test Count | Owner | Notes |
|-------------|------------|-----------|------------|-------|-------|
| FR1: Tool registration | API | R-003 | 2 | Dev | All 7 tools registered, health check |
| FR10: API key retrieval | Unit | R-002 | 2 | Dev | Mock auth injection, runtime retrieval |
| FR13: Auth error handling | API | R-002 | 1 | Dev | Missing/invalid key scenarios |
| FR23: Output format parity | API | R-004 | 3 | QA | Compare standalone vs Composio (languages, templates, create_project) |
| FR31: Network error handling | Unit | R-005 | 1 | Dev | Timeout, connection failures |
| FR42: 100% feature parity | API | R-004 | 2 | QA | Full input/output comparison for critical tools |
| FR52: Zero client config | E2E | - | 1 | QA | Claude Desktop connects via Rube without Submagic config |

**Total P0**: 12 tests, 24 hours (~2 hours per test, includes setup/validation)

### P1 (High) - Run on PR to main

**Criteria**: Important features + Medium risk (3-5) + Common workflows

| Requirement | Test Level | Risk Link | Test Count | Owner | Notes |
|-------------|------------|-----------|------------|-------|-------|
| FR14: list_languages execution | API | R-004 | 1 | QA | Returns 107+ languages |
| FR15: list_templates execution | API | R-004 | 1 | QA | Returns 30+ templates |
| FR16-17: create_project full workflow | API | R-004, R-005 | 3 | QA | All 12 params, project_id returned, latency measured |
| FR18-19: get_project status polling | API | - | 2 | QA | Status updates, completion detection |
| FR20-22: update/export/magic_clips | API | R-004 | 3 | QA | Settings updates, dimension enums, YouTube clips |
| FR24-30: Input validation | Unit | R-006 | 6 | Dev | Required params, enums, URLs, ranges |
| FR38-41: Async behavior | API | R-009 | 2 | Dev | Concurrent calls, timeout handling |

**Total P1**: 18 tests, 18 hours (~1 hour per test)

### P2 (Medium) - Run nightly/weekly

**Criteria**: Secondary features + Low risk (1-3) + Edge cases

| Requirement | Test Level | Risk Link | Test Count | Owner | Notes |
|-------------|------------|-----------|------------|-------|-------|
| FR32-33: Submagic API errors | API | R-010 | 3 | Dev | Rate limits, invalid requests, translation |
| FR34: Auth error messages | Unit | R-001 | 2 | Dev | Check for API key leakage |
| FR47-51: Deployment operations | E2E | R-007, R-008 | 4 | Ops | Railway deploy, restart, env vars, uptime |
| FR56-59: Migration validation | E2E | - | 3 | QA | Standalone removal, behavior consistency |
| FR60-63: Observability | API | - | 3 | Ops | Logs visible, errors traceable, status checks |

**Total P2**: 15 tests, 7.5 hours (~0.5 hour per test)

### P3 (Low) - Run on-demand

**Criteria**: Nice-to-have + Exploratory + Edge cases

| Requirement | Test Level | Test Count | Owner | Notes |
|-------------|------------|------------|-------|-------|
| FR6: Tool metadata quality | API | 2 | Dev | Descriptions, schemas readable |
| FR35: Execution logs | API | 2 | Ops | Transient failures logged |
| FR43-46: Advanced parity checks | API | 4 | QA | Response times, rate limit headers |

**Total P3**: 8 tests, 2 hours (~0.25 hour per test)

---

## Execution Order

### Smoke Tests (<5 min)

**Purpose**: Fast feedback, catch build-breaking issues

- [ ] Server starts and stays running (30s)
- [ ] All 7 tools registered with Composio (1min)
- [ ] `list_languages` returns data (1min)
- [ ] Auth credential injection works (mock) (1min)
- [ ] Railway deployment health check passes (1min)

**Total**: 5 scenarios, ~5 minutes

### P0 Tests (<15 min)

**Purpose**: Critical path validation - blocks release if fails

- [ ] Tool registration health check (API)
- [ ] API key retrieval from Composio auth (Unit)
- [ ] Auth error handling (API)
- [ ] Output format parity: list_languages (API)
- [ ] Output format parity: list_templates (API)
- [ ] Output format parity: create_project (API)
- [ ] Network error handling (Unit)
- [ ] Feature parity: create_project vs standalone (API)
- [ ] Feature parity: get_project vs standalone (API)
- [ ] Zero client config: Claude Desktop connection (E2E)
- [ ] Zero client config: Claude Code connection (E2E)
- [ ] Zero client config: Tool execution via Rube (E2E)

**Total**: 12 scenarios, ~15 minutes

### P1 Tests (<30 min)

**Purpose**: Important feature coverage

- [ ] list_languages execution (API)
- [ ] list_templates execution (API)
- [ ] create_project with all params (API)
- [ ] create_project latency benchmark (API)
- [ ] create_project with minimal params (API)
- [ ] get_project status polling (API)
- [ ] get_project completion detection (API)
- [ ] update_project settings (API)
- [ ] export_project dimensions (API)
- [ ] create_magic_clips YouTube (API)
- [ ] Input validation: required params (Unit)
- [ ] Input validation: enums (Unit)
- [ ] Input validation: URLs (Unit)
- [ ] Input validation: numeric ranges (Unit)
- [ ] Input validation: optional fields (Unit)
- [ ] Input validation: error messages (Unit)
- [ ] Concurrent tool calls (API)
- [ ] Timeout handling (API)

**Total**: 18 scenarios, ~30 minutes

### P2/P3 Tests (<45 min)

**Purpose**: Full regression coverage

**P2:**
- [ ] Submagic rate limit error (API)
- [ ] Submagic invalid request error (API)
- [ ] Submagic error translation (API)
- [ ] Auth error sanitization (Unit)
- [ ] Auth error no key leakage (Unit)
- [ ] Railway deployment (E2E)
- [ ] Railway restart recovery (E2E)
- [ ] Railway env vars loaded (E2E)
- [ ] Railway uptime validation (E2E)
- [ ] Migration: Standalone removal (E2E)
- [ ] Migration: Behavior consistency (E2E)
- [ ] Migration: API key from Composio only (E2E)
- [ ] Logs visible in dashboard (API)
- [ ] Errors traceable in dashboard (API)
- [ ] Status checks available (API)

**P3:**
- [ ] Tool metadata descriptions (API)
- [ ] Tool metadata schemas (API)
- [ ] Transient failure logging (API)
- [ ] Transient failure recovery (API)
- [ ] Response time comparison (API)
- [ ] Response time no degradation (API)
- [ ] Rate limit headers preserved (API)
- [ ] Rate limit headers visible (API)

**Total**: 23 scenarios, ~45 minutes

---

## Resource Estimates

### Test Development Effort

| Priority | Count | Hours/Test | Total Hours | Notes |
|----------|-------|------------|-------------|-------|
| P0 | 12 | 2.0 | 24.0 | Complex setup, mocking, parity validation |
| P1 | 18 | 1.0 | 18.0 | Standard API testing, input validation |
| P2 | 15 | 0.5 | 7.5 | Error scenarios, deployment validation |
| P3 | 8 | 0.25 | 2.0 | Observability, exploratory |
| **Total** | **53** | **-** | **51.5** | **~6.5 days (1 person)** |

### Prerequisites

**Test Data:**
- `SubmagicMockClient` factory (faker-based, deterministic responses)
- `composio_auth_fixture` (mock auth credential injection)
- `railway_deploy_fixture` (isolated deployment environment)

**Tooling:**
- **Pytest** for unit and API tests
- **Playwright** for E2E tests (Claude Desktop interaction)
- **httpx-mock** for API response stubbing
- **pytest-asyncio** for async test support
- **Docker Compose** for local integration testing

**Environment:**
- Local development: Mock Composio SDK responses
- CI/CD: Railway preview deployments for E2E tests
- Staging: Real Composio connection with test API key

---

## Quality Gate Criteria

### Pass/Fail Thresholds

- **P0 pass rate**: 100% (no exceptions - blocks release)
- **P1 pass rate**: ≥95% (waivers required for failures)
- **P2/P3 pass rate**: ≥90% (informational)
- **High-risk mitigations**: 100% complete or approved waivers
- **Feature parity**: 100% (FR42 - non-negotiable)

### Coverage Targets

- **Critical paths**: ≥80% (tool execution workflows)
- **Security scenarios**: 100% (API key handling, error sanitization)
- **Business logic**: ≥70% (input validation, error handling)
- **Edge cases**: ≥50% (rate limits, network failures)

### Non-Negotiable Requirements

- [ ] All P0 tests pass
- [ ] No high-risk (≥6) items unmitigated
- [ ] Security tests (SEC category) pass 100%
- [ ] Feature parity tests (R-004) pass 100%
- [ ] Zero client config validated (FR52)
- [ ] Latency overhead < 500ms (NFR-P1)

---

## Mitigation Plans

### R-001: API Key Exposure in Logs/Errors (Score: 6)

**Mitigation Strategy:**
- Implement `sanitize_log_output` function to redact API keys (pattern: `sk_...`)
- Test all error messages for key leakage (Unit: P2)
- Code review checklist: No `print(api_key)` or `logger.debug(auth_credentials)`

**Owner:** Dev Team
**Timeline:** Sprint 1, Week 1
**Status:** Planned
**Verification:** 
- Unit test: `test_auth_error_no_key_leakage`
- Manual review: Check Railway logs for any key exposure

---

### R-002: Composio Auth Credential Injection Fails (Score: 6)

**Mitigation Strategy:**
- Mock `auth_credentials` dict in unit tests
- Validate credential retrieval in isolated test (before tool execution)
- Document expected auth structure in README

**Owner:** Dev Team
**Timeline:** Sprint 1, Week 1
**Status:** Planned
**Verification:**
- Unit test: `test_auth_credential_injection_mock`
- API test: `test_auth_error_handling` (missing credentials)

---

### R-003: Tool Registration Fails Silently (Score: 6)

**Mitigation Strategy:**
- Add `/health` endpoint that lists all registered tools
- CI/CD smoke test: Verify all 7 tools present after deploy
- Log tool registration success/failure at startup

**Owner:** Dev Team
**Timeline:** Sprint 1, Week 1
**Status:** Planned
**Verification:**
- API test: `test_tool_registration_health_check`
- E2E test: `test_all_tools_discoverable_via_rube`

---

### R-004: Feature Parity Break (Score: 9) **CRITICAL BLOCKER**

**Mitigation Strategy:**
- Contract tests: Compare standalone vs Composio outputs for identical inputs
- Version lock: Pin Composio SDK version to avoid breaking changes
- Regression suite: Run standalone tests against Composio version

**Owner:** QA Team
**Timeline:** Sprint 2, Week 1
**Status:** Planned
**Verification:**
- API tests: `test_feature_parity_*` (3 tests for list_languages, list_templates, create_project)
- E2E test: `test_migration_behavior_consistency`

---

### R-005: Composio Proxy Latency Overhead (Score: 6)

**Mitigation Strategy:**
- Benchmark tests: Measure latency standalone vs Composio
- Performance budget: Fail if overhead > 500ms (NFR-P1)
- Investigate caching if overhead is unacceptable

**Owner:** QA Team
**Timeline:** Sprint 2, Week 2
**Status:** Planned
**Verification:**
- API test: `test_create_project_latency_benchmark`
- Manual validation: Compare real-world execution times

---

## Assumptions and Dependencies

### Assumptions

1. Composio SDK supports Python 3.10+ (validated via docs)
2. Composio auth credential injection works as documented
3. Railway deployment model is compatible with "always-on" process
4. Submagic API behavior remains stable during migration
5. Rube MCP connectivity works with HTTP Streamable transport

### Dependencies

1. **Composio SDK availability** - Required before Sprint 1, Week 1
2. **Railway account setup** - Required before Sprint 1, Week 2
3. **Submagic test API key** - Required for all API tests (isolation from production)
4. **Claude Desktop test environment** - Required for E2E tests (Sprint 2, Week 2)

### Risks to Plan

- **Risk**: Composio SDK has breaking changes between research and implementation
  - **Impact**: Rework auth/tool patterns, delay Sprint 1
  - **Contingency**: Pin SDK version, test early, document workarounds

- **Risk**: Railway free tier limits cause deployment failures
  - **Impact**: Need paid plan, budget approval
  - **Contingency**: Evaluate alternative hosting (Fly.io, Render)

- **Risk**: Feature parity impossible due to Composio SDK limitations
  - **Impact**: Must maintain dual-mode (standalone + Composio)
  - **Contingency**: Document limitations, provide standalone fallback

---

## Detailed Test Scenarios

### Epic 1: Foundation & Composio Integration

#### Story 1.1: Project Initialization & Dependencies

**Test 1.1.1 (P2, Unit): Project structure created correctly**
- **Level**: Unit (file system check)
- **Setup**: Clone repo, run setup script
- **Steps**: 
  1. Verify `src/submagic_composio/` exists
  2. Verify `pyproject.toml` contains `composio-core`, `httpx`, `pydantic`
  3. Verify `Dockerfile` builds without errors
- **Expected**: All files present, build succeeds
- **Priority**: P2 (setup validation)
- **Risk**: R-012 (build failures)

**Test 1.1.2 (P3, Unit): Python 3.10+ compatibility**
- **Level**: Unit (version check)
- **Setup**: Run tests in Python 3.10, 3.11, 3.12 environments
- **Steps**: Execute `pytest` in each environment
- **Expected**: All tests pass in all versions
- **Priority**: P3 (compatibility validation)
- **Risk**: R-015 (SDK version incompatibility)

#### Story 1.2: Core Application Entry Point

**Test 1.2.1 (P0, API): Server starts and stays running**
- **Level**: API (process validation)
- **Setup**: Mock `COMPOSIO_API_KEY` env var
- **Steps**:
  1. Start `app.py` in subprocess
  2. Wait 5 seconds
  3. Check process still running
  4. Send SIGTERM, verify graceful shutdown
- **Expected**: Process runs without crashing, logs "Server started"
- **Priority**: P0 (smoke test)
- **Risk**: R-003 (registration failures)

**Test 1.2.2 (P1, Unit): Missing env var error handling**
- **Level**: Unit (error handling)
- **Setup**: Unset `COMPOSIO_API_KEY`
- **Steps**: Import app.py, catch exception
- **Expected**: Raises `EnvironmentError` with message "COMPOSIO_API_KEY required"
- **Priority**: P1 (error handling)
- **Risk**: R-002 (auth failures)

#### Story 1.3: Shared Utilities & Base Client

**Test 1.3.1 (P1, Unit): SubmagicClient instantiation**
- **Level**: Unit (client creation)
- **Setup**: Mock API key
- **Steps**:
  1. Create `SubmagicClient(api_key="test_key")`
  2. Verify `httpx.AsyncClient` created
  3. Verify timeout set to 120s
- **Expected**: Client initialized with correct config
- **Priority**: P1 (core utility)
- **Risk**: R-009 (async conflicts)

**Test 1.3.2 (P1, Unit): format_markdown_response utility**
- **Level**: Unit (formatting)
- **Setup**: Sample API response data
- **Steps**: Call `format_markdown_response(data)`
- **Expected**: Returns markdown string with correct formatting
- **Priority**: P1 (output formatting)
- **Risk**: R-013 (formatting inconsistencies)

**Test 1.3.3 (P1, Unit): SubmagicAPIError custom exception**
- **Level**: Unit (error handling)
- **Setup**: Simulate API error (status 500)
- **Steps**: Catch `SubmagicAPIError`, check attributes
- **Expected**: Error includes status code, message, original response
- **Priority**: P1 (error handling)
- **Risk**: R-014 (error message quality)

---

### Epic 2: Submagic Tool Implementation

#### Story 2.1: Information Tools (Languages & Templates)

**Test 2.1.1 (P0, API): list_languages feature parity**
- **Level**: API (contract test)
- **Setup**: 
  - Standalone version: Call `submagic_list_languages()` directly
  - Composio version: Call via `composio.tools.custom_tool`
- **Steps**:
  1. Execute both versions with same mock Submagic API response
  2. Compare outputs character-by-character
- **Expected**: Outputs identical (same language count, same formatting)
- **Priority**: P0 (feature parity - R-004)
- **Risk**: R-004 (critical blocker)

**Test 2.1.2 (P0, API): list_templates feature parity**
- **Level**: API (contract test)
- **Setup**: Same as 2.1.1
- **Steps**: Compare standalone vs Composio outputs
- **Expected**: Outputs identical (30+ templates, same names)
- **Priority**: P0 (feature parity - R-004)
- **Risk**: R-004 (critical blocker)

**Test 2.1.3 (P1, API): list_languages execution via Composio**
- **Level**: API (functional test)
- **Setup**: Mock Composio auth credentials
- **Steps**:
  1. Call `list_languages` tool with `auth_credentials={"api_key": "test"}`
  2. Verify Submagic API called with correct headers
  3. Verify markdown response returned
- **Expected**: Returns list of 107+ languages
- **Priority**: P1 (functional validation)
- **Risk**: R-002 (auth injection)

**Test 2.1.4 (P1, API): list_templates execution via Composio**
- **Level**: API (functional test)
- **Setup**: Same as 2.1.3
- **Steps**: Execute `list_templates` tool
- **Expected**: Returns list of 30+ templates (Hormozi, Sara, etc.)
- **Priority**: P1 (functional validation)
- **Risk**: R-002 (auth injection)

#### Story 2.2: Project Management Tools (Create, Get, Update)

**Test 2.2.1 (P0, API): create_project feature parity**
- **Level**: API (contract test)
- **Setup**: Standalone vs Composio comparison
- **Steps**:
  1. Call both with identical 12-parameter input
  2. Compare `project_id`, status, all output fields
- **Expected**: Outputs identical
- **Priority**: P0 (feature parity - R-004)
- **Risk**: R-004 (critical blocker)

**Test 2.2.2 (P1, API): create_project all parameters**
- **Level**: API (functional test)
- **Setup**: Mock Composio auth, mock Submagic API
- **Steps**:
  1. Call `create_project` with all 12 params (video_url, language, template_id, captions, zooms, b_rolls, silence_removal, filler_word_removal, ai_enhanced, min_clip_length, max_clip_length, output_dimensions)
  2. Verify all params passed to Submagic API
  3. Verify project_id returned
- **Expected**: All parameters validated and passed correctly
- **Priority**: P1 (comprehensive input validation)
- **Risk**: R-006 (Pydantic incompatibility)

**Test 2.2.3 (P1, API): create_project latency benchmark**
- **Level**: API (performance test)
- **Setup**: Real Composio connection, test API key
- **Steps**:
  1. Measure standalone execution time (baseline)
  2. Measure Composio execution time
  3. Calculate overhead
- **Expected**: Overhead < 500ms (NFR-P1)
- **Priority**: P1 (performance validation)
- **Risk**: R-005 (latency overhead)

**Test 2.2.4 (P1, API): create_project minimal parameters**
- **Level**: API (edge case)
- **Setup**: Mock auth, minimal input (video_url, language only)
- **Steps**: Call `create_project` with only required params
- **Expected**: Optional params use defaults, project created successfully
- **Priority**: P1 (optional parameter validation)
- **Risk**: R-006 (validation issues)

**Test 2.2.5 (P1, API): get_project status polling**
- **Level**: API (functional test)
- **Setup**: Mock project_id from create_project
- **Steps**:
  1. Call `get_project(project_id="test_id")`
  2. Verify status returned (pending/processing/completed)
  3. Verify progress percentage present
- **Expected**: Returns status and progress correctly
- **Priority**: P1 (core functionality)
- **Risk**: R-004 (feature parity)

**Test 2.2.6 (P1, API): get_project completion detection**
- **Level**: API (workflow test)
- **Setup**: Mock completed project
- **Steps**:
  1. Call `get_project` with completed project_id
  2. Verify download_url present
  3. Verify status = "completed"
- **Expected**: Download URL available for completed projects
- **Priority**: P1 (workflow completion)
- **Risk**: R-004 (feature parity)

**Test 2.2.7 (P1, API): update_project settings**
- **Level**: API (functional test)
- **Setup**: Mock existing project_id
- **Steps**:
  1. Call `update_project(project_id, captions=False)`
  2. Verify Submagic API receives update request
  3. Verify success confirmation returned
- **Expected**: Settings updated successfully
- **Priority**: P1 (core functionality)
- **Risk**: R-004 (feature parity)

#### Story 2.3: Advanced Tools (Export & Magic Clips)

**Test 2.3.1 (P1, API): export_project dimensions enum**
- **Level**: API (functional test)
- **Setup**: Mock completed project_id
- **Steps**:
  1. Call `export_project(project_id, dimensions="9:16")`
  2. Verify enum validated (9:16, 1:1, 16:9, 4:5)
  3. Verify export request sent
- **Expected**: Dimension enum validated correctly
- **Priority**: P1 (enum validation)
- **Risk**: R-006 (Pydantic/enum issues)

**Test 2.3.2 (P1, API): create_magic_clips YouTube URL**
- **Level**: API (functional test)
- **Setup**: Mock valid YouTube URL
- **Steps**:
  1. Call `create_magic_clips(youtube_url="https://youtube.com/watch?v=...")`
  2. Verify URL validation
  3. Verify clips list returned with IDs
- **Expected**: YouTube URL validated, clips created
- **Priority**: P1 (core functionality)
- **Risk**: R-006 (URL validation)

**Test 2.3.3 (P1, Unit): create_magic_clips invalid URL**
- **Level**: Unit (validation test)
- **Setup**: Invalid URL input
- **Steps**:
  1. Attempt `create_magic_clips(youtube_url="not-a-url")`
  2. Verify ValidationError raised
  3. Verify error message clear
- **Expected**: ValidationError with helpful message
- **Priority**: P1 (input validation)
- **Risk**: R-006 (validation error handling)

---

### Epic 3: Authentication & Deployment

#### Story 3.1: Auth Config Setup

**Test 3.1.1 (P2, API): Auth config creation**
- **Level**: API (setup validation)
- **Setup**: One-time script execution
- **Steps**:
  1. Run auth setup script
  2. Verify "submagic" toolkit config created
  3. Retrieve `auth_config_id`
- **Expected**: Auth config created, ID returned
- **Priority**: P2 (one-time setup)
- **Risk**: R-002 (auth setup failure)

**Test 3.1.2 (P0, Unit): Auth credential injection mock**
- **Level**: Unit (auth validation)
- **Setup**: Mock `auth_credentials` dict
- **Steps**:
  1. Create mock: `{"api_key": "sk_test_123"}`
  2. Pass to tool function
  3. Verify API key extracted correctly
- **Expected**: API key retrieved from auth_credentials
- **Priority**: P0 (critical auth pattern)
- **Risk**: R-002 (auth injection failure)

#### Story 3.2: User Connection Flow

**Test 3.2.1 (P0, API): Auth error handling - missing credentials**
- **Level**: API (error handling)
- **Setup**: Empty `auth_credentials` dict
- **Steps**:
  1. Call any tool with missing auth
  2. Verify error raised
  3. Check error message helpful
- **Expected**: AuthenticationError with message: "Submagic API key not configured"
- **Priority**: P0 (auth error handling)
- **Risk**: R-002 (auth failures)

**Test 3.2.2 (P2, Unit): Auth error message sanitization**
- **Level**: Unit (security test)
- **Setup**: Trigger auth error with real API key pattern
- **Steps**:
  1. Force auth error: `auth_credentials={"api_key": "sk_live_REAL_KEY"}`
  2. Capture error message
  3. Verify API key NOT in message
- **Expected**: Error message contains "API key invalid" but NOT the actual key
- **Priority**: P2 (security - R-001)
- **Risk**: R-001 (key exposure)

**Test 3.2.3 (P2, Unit): Log output sanitization**
- **Level**: Unit (security test)
- **Setup**: Enable debug logging
- **Steps**:
  1. Execute tool with API key
  2. Capture log output
  3. Search for API key patterns (sk_*, api_key:)
- **Expected**: Logs show "api_key=***REDACTED***" instead of real key
- **Priority**: P2 (security - R-001)
- **Risk**: R-001 (key exposure)

#### Story 3.3: Production Deployment

**Test 3.3.1 (P0, E2E): Zero client config - Claude Desktop**
- **Level**: E2E (user workflow)
- **Setup**: Clean Claude Desktop config (no Submagic entry)
- **Steps**:
  1. Ensure Rube MCP connected in Claude Desktop
  2. Ask Claude: "List available Submagic tools"
  3. Verify all 7 tools shown
  4. Execute `list_languages` via chat
  5. Verify languages returned
- **Expected**: Tools discoverable and executable without Submagic-specific config
- **Priority**: P0 (core success criterion - FR52)
- **Risk**: None (validation only)

**Test 3.3.2 (P0, E2E): Zero client config - Claude Code**
- **Level**: E2E (user workflow)
- **Setup**: Clean Claude Code config (no Submagic entry)
- **Steps**: Same as 3.3.1 but in Claude Code
- **Expected**: Tools work identically in Claude Code
- **Priority**: P0 (multi-client validation)
- **Risk**: None (validation only)

**Test 3.3.3 (P0, E2E): Tool execution via Rube MCP**
- **Level**: E2E (integration validation)
- **Setup**: Full Rube MCP connection
- **Steps**:
  1. Execute `list_languages` via Rube
  2. Execute `create_project` with test video URL
  3. Verify project_id returned
- **Expected**: All tools executable via Rube MCP
- **Priority**: P0 (integration validation)
- **Risk**: R-003 (tool registration)

**Test 3.3.4 (P2, E2E): Railway deployment**
- **Level**: E2E (deployment validation)
- **Setup**: Railway account, GitHub repo connected
- **Steps**:
  1. Trigger Railway deployment
  2. Verify service starts
  3. Check health endpoint
  4. Verify logs show "Server started"
- **Expected**: Deployment succeeds, service healthy
- **Priority**: P2 (deployment validation)
- **Risk**: R-007 (deployment failures)

**Test 3.3.5 (P2, E2E): Railway restart recovery**
- **Level**: E2E (reliability test)
- **Setup**: Deployed Railway service
- **Steps**:
  1. Trigger manual restart
  2. Wait for service to come back up
  3. Verify all 7 tools still registered
  4. Execute `list_languages` to confirm
- **Expected**: Service recovers, tools re-registered automatically
- **Priority**: P2 (reliability validation)
- **Risk**: R-007 (restart failures)

**Test 3.3.6 (P2, E2E): Railway environment variables**
- **Level**: E2E (config validation)
- **Setup**: Railway env vars set
- **Steps**:
  1. Verify `COMPOSIO_API_KEY` loaded
  2. Verify service logs show successful auth
  3. Verify tools executable
- **Expected**: Environment variables loaded correctly
- **Priority**: P2 (config validation)
- **Risk**: R-008 (env var issues)

**Test 3.3.7 (P2, E2E): Railway uptime validation**
- **Level**: E2E (monitoring test)
- **Setup**: Deployed service running 24+ hours
- **Steps**:
  1. Check service status after 24 hours
  2. Execute `list_languages` to verify still working
  3. Check memory usage (should be stable)
- **Expected**: Service still running, no memory leaks
- **Priority**: P2 (reliability monitoring)
- **Risk**: R-011 (memory leaks)

---

## Input Validation Test Matrix

### Required Parameters

| Test | Parameter | Input | Expected | Priority | Risk |
|------|-----------|-------|----------|----------|------|
| 2.V.1 | video_url (create_project) | Missing | ValidationError: "video_url required" | P1 | R-006 |
| 2.V.2 | language (create_project) | Missing | ValidationError: "language required" | P1 | R-006 |
| 2.V.3 | project_id (get_project) | Missing | ValidationError: "project_id required" | P1 | R-006 |
| 2.V.4 | youtube_url (magic_clips) | Missing | ValidationError: "youtube_url required" | P1 | R-006 |

### Enum Validation

| Test | Parameter | Input | Expected | Priority | Risk |
|------|-----------|-------|----------|----------|------|
| 2.V.5 | silence_removal | "invalid" | ValidationError: "Must be none/soft/aggressive" | P1 | R-006 |
| 2.V.6 | output_dimensions | "21:9" | ValidationError: "Must be 9:16/1:1/16:9/4:5" | P1 | R-006 |
| 2.V.7 | silence_removal | "none" | Accepted | P1 | R-006 |
| 2.V.8 | output_dimensions | "9:16" | Accepted | P1 | R-006 |

### URL Validation

| Test | Parameter | Input | Expected | Priority | Risk |
|------|-----------|-------|----------|----------|------|
| 2.V.9 | video_url | "not-a-url" | ValidationError: "Invalid URL format" | P1 | R-006 |
| 2.V.10 | video_url | "http://example.com/video.mp4" | Accepted | P1 | R-006 |
| 2.V.11 | youtube_url | "not-youtube" | ValidationError: "Must be YouTube URL" | P1 | R-006 |
| 2.V.12 | youtube_url | "https://youtube.com/watch?v=abc" | Accepted | P1 | R-006 |

### Numeric Range Validation

| Test | Parameter | Input | Expected | Priority | Risk |
|------|-----------|-------|----------|----------|------|
| 2.V.13 | min_clip_length | -5 | ValidationError: "Must be positive" | P1 | R-006 |
| 2.V.14 | max_clip_length | 0 | ValidationError: "Must be positive" | P1 | R-006 |
| 2.V.15 | min_clip_length | 30 | Accepted | P1 | R-006 |
| 2.V.16 | max_clip_length | 180 | Accepted | P1 | R-006 |

### Optional Fields

| Test | Parameter | Input | Expected | Priority | Risk |
|------|-----------|-------|----------|----------|------|
| 2.V.17 | template_id | None | Accepted (uses default) | P1 | R-006 |
| 2.V.18 | captions | None | Accepted (defaults to True) | P1 | R-006 |
| 2.V.19 | ai_enhanced | None | Accepted (defaults to False) | P1 | R-006 |

---

## Error Handling Test Matrix

### Network Errors

| Test | Scenario | Expected Behavior | Priority | Risk |
|------|----------|-------------------|----------|------|
| 2.E.1 | Connection timeout (120s) | Raises TimeoutError with message "Submagic API request timed out" | P0 | R-016 |
| 2.E.2 | Connection refused | Raises ConnectionError with message "Cannot reach Submagic API" | P0 | R-031 |
| 2.E.3 | DNS failure | Raises ConnectionError with message "DNS lookup failed" | P1 | R-031 |

### Submagic API Errors

| Test | Status Code | Expected Behavior | Priority | Risk |
|------|-------------|-------------------|----------|------|
| 2.E.4 | 401 Unauthorized | Raises AuthenticationError: "Invalid Submagic API key" | P0 | R-002 |
| 2.E.5 | 429 Rate Limit | Raises RateLimitError: "Rate limit exceeded. Retry after X seconds" | P2 | R-010 |
| 2.E.6 | 400 Bad Request | Raises ValidationError with Submagic error message | P2 | R-032 |
| 2.E.7 | 500 Internal Server | Raises SubmagicAPIError: "Submagic service error. Retry later" | P2 | R-033 |

### Auth Errors

| Test | Scenario | Expected Behavior | Priority | Risk |
|------|----------|-------------------|----------|------|
| 2.E.8 | Missing auth_credentials | Raises AuthenticationError: "Submagic API key not configured in Composio" | P0 | R-002 |
| 2.E.9 | Empty api_key in auth | Raises AuthenticationError: "Submagic API key is empty" | P0 | R-002 |
| 2.E.10 | Invalid key format | Raises AuthenticationError: "Invalid API key format" | P1 | R-002 |

---

## Performance Benchmarks

### Latency Targets

| Operation | Standalone Baseline | Composio Target | Max Acceptable | Priority | Risk |
|-----------|---------------------|-----------------|----------------|----------|------|
| list_languages | 150ms | 300ms | 650ms | P1 | R-005 |
| list_templates | 200ms | 350ms | 700ms | P1 | R-005 |
| create_project | 800ms | 1100ms | 1300ms | P1 | R-005 |
| get_project | 100ms | 250ms | 600ms | P2 | R-005 |
| update_project | 400ms | 650ms | 900ms | P2 | R-005 |

**Measurement Method:**
- Use `pytest-benchmark` for consistent timing
- Average of 10 executions, discard outliers
- Measure from SDK call to response received
- Run on same hardware/network for both versions

---

## Migration Validation

### Standalone vs Composio Comparison

| Aspect | Test | Expected Result | Priority | Risk |
|--------|------|-----------------|----------|------|
| Tool names | Compare tool registries | Identical names (submagic_list_languages, etc.) | P0 | R-004 |
| Parameter schemas | Compare input schemas | Identical required/optional params | P0 | R-004 |
| Output formats | Compare response structures | Identical markdown formatting | P0 | R-004 |
| Error messages | Compare error scenarios | Identical user-facing messages | P1 | R-014 |
| Response times | Benchmark comparison | < 500ms overhead | P1 | R-005 |

### Migration Checklist

- [ ] Standalone Submagic config removed from Claude Desktop
- [ ] Standalone Submagic config removed from Claude Code
- [ ] API key removed from local .env file
- [ ] API key exists only in Composio dashboard
- [ ] All 7 tools executable via Rube MCP
- [ ] Output identical to standalone for same inputs
- [ ] No client-side configuration changes needed
- [ ] Latency overhead acceptable (< 500ms)

---

## Observability & Debugging

### Logs Validation

| Test | Log Type | Expected Content | Priority | Risk |
|------|----------|------------------|----------|------|
| 3.O.1 | Startup logs | "Server started", "7 tools registered" | P2 | R-060 |
| 3.O.2 | Tool execution logs | Tool name, execution time, success/failure | P2 | R-060 |
| 3.O.3 | Error logs | Error type, sanitized message (no API keys) | P2 | R-001 |
| 3.O.4 | Auth logs | "Auth credentials loaded", connection status | P2 | R-061 |

### Dashboard Validation

| Test | Feature | Expected Behavior | Priority | Risk |
|------|---------|-------------------|----------|------|
| 3.O.5 | Tool execution history | Shows last 100 executions with timestamps | P2 | R-060 |
| 3.O.6 | Error traceability | Click error → view full stack trace | P2 | R-061 |
| 3.O.7 | Status checks | Health endpoint shows "healthy", lists all tools | P2 | R-062 |
| 3.O.8 | API key status | Shows "configured" if key present, "missing" if not | P2 | R-063 |

---

## Test Automation Strategy

### CI/CD Pipeline

**Stage 1: Unit Tests (on every push)**
- Run all Unit tests (17 tests, ~3 minutes)
- Coverage: Input validation, utilities, error handling
- Fail build if any test fails or coverage < 80%

**Stage 2: API Tests (on PR to main)**
- Run P0 + P1 API tests (30 tests, ~15 minutes)
- Use mocked Composio SDK and Submagic API
- Fail PR if P0 fails, warn if P1 fails

**Stage 3: E2E Tests (on merge to main)**
- Deploy to Railway preview environment
- Run all E2E tests (8 tests, ~20 minutes)
- Validate zero client config, tool execution via Rube
- Manual approval required if any failures

**Stage 4: Performance Tests (nightly)**
- Run latency benchmarks
- Compare against baseline
- Alert if overhead > 500ms

### Test Data Management

**Mock Data:**
- `fixtures/submagic_responses.json` - Sample Submagic API responses
- `fixtures/auth_credentials.json` - Mock auth payloads
- Use `faker` for dynamic test data (video URLs, project IDs)

**Test Isolation:**
- Each test creates its own mock data
- No shared state between tests
- Cleanup after each test (even on failure)

---

## Approval

**Test Design Approved By:**

- [ ] Product Manager: Sid, Date: _______
- [ ] Tech Lead: Sid, Date: _______
- [ ] QA Lead: Sid, Date: _______

**Comments:**

---

## Appendix

### Knowledge Base References

- `risk-governance.md` - Risk classification framework (6 categories, scoring matrix)
- `probability-impact.md` - Risk scoring methodology (1-9 scale, gate decision rules)
- `test-levels-framework.md` - Test level selection (E2E vs API vs Unit)
- `test-priorities-matrix.md` - P0-P3 prioritization (risk-based mapping)

### Related Documents

- **PRD**: [docs/prd.md](./prd.md) - 63 functional requirements, success criteria
- **Architecture**: [docs/architecture.md](./architecture.md) - Composio custom tools pattern
- **Epics**: [docs/epics.md](./epics.md) - 3 epics, 9 stories breakdown
- **API Docs**: [docs/submagic-api.md](./submagic-api.md) - Submagic API reference

### Test Framework Recommendations

**Primary Framework: Pytest + Playwright**

```bash
# Install dependencies
pip install pytest pytest-asyncio pytest-benchmark httpx-mock playwright
playwright install
```

**Project Structure:**
```
tests/
├── unit/                      # Unit tests (17 tests)
│   ├── test_client.py         # SubmagicClient tests
│   ├── test_validation.py     # Input validation tests
│   └── test_auth.py           # Auth error handling tests
├── integration/               # API tests (28 tests)
│   ├── test_info_tools.py     # list_languages, list_templates
│   ├── test_project_tools.py  # create, get, update, export
│   └── test_magic_clips.py    # create_magic_clips
├── e2e/                       # E2E tests (8 tests)
│   ├── test_claude_desktop.py # Claude Desktop integration
│   ├── test_claude_code.py    # Claude Code integration
│   └── test_railway.py        # Deployment validation
├── fixtures/                  # Test data
│   ├── submagic_responses.json
│   └── auth_credentials.json
└── conftest.py                # Shared fixtures
```

**Sample Test:**

```python
# tests/integration/test_info_tools.py
import pytest
from unittest.mock import AsyncMock, patch

@pytest.mark.asyncio
async def test_list_languages_execution(mock_auth_credentials):
    """Test 2.1.3: list_languages execution via Composio"""
    # Arrange
    from submagic_composio.tools.list_languages import list_languages
    
    with patch('submagic_composio.client.SubmagicClient') as mock_client:
        mock_client.return_value.get_languages = AsyncMock(
            return_value={"languages": [{"code": "en", "name": "English"}] * 107}
        )
        
        # Act
        result = await list_languages(
            execute_request=None,
            auth_credentials=mock_auth_credentials
        )
        
        # Assert
        assert "English" in result
        assert result.count("English") >= 107
        assert "Available Languages" in result  # Markdown heading
```

---

**Generated by**: BMAD TEA Agent - Test Architect Module
**Workflow**: `.bmad/bmm/testarch/test-design`
**Version**: 4.0 (BMad v6)
**Generation Time**: 2025-11-22

