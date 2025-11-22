# API Contracts - Submagic MCP Server

## Overview

The Submagic MCP Server exposes **7 MCP tools** that act as the API surface for AI agents (Claude, etc.). Each tool provides access to specific Submagic API functionality through the Model Context Protocol.

**API Base URL:** `https://api.submagic.co/v1`

**Authentication:** All requests require `x-api-key` header with Submagic API key

**Transport:** stdio (standard input/output for MCP communication)

---

## MCP Tools (API Endpoints)

### 1. submagic_list_languages

**Purpose:** Retrieve list of supported transcription languages

**Input Parameters:** None

**Returns:** 
- List of 107+ language codes with names
- Format: `{code: "en", name: "English"}`

**Rate Limit:** 1000 requests/hour

**API Endpoint:** `GET /languages`

**Use Case:** Determine which language code to use before creating a project

**Example Output:**
```
- **en** - English
- **es** - Spanish  
- **cmn_en** - Chinese Mandarin (English subtitles)
```

---

### 2. submagic_list_templates

**Purpose:** Get available video styling templates

**Input Parameters:** None

**Returns:**
- List of 30+ template names
- Categories: Hormozi series, Beast, Sara, etc.

**Rate Limit:** 1000 requests/hour

**API Endpoint:** `GET /templates`

**Use Case:** Choose template styling before creating project

**Example Output:**
```
- Hormozi 1
- Hormozi 2
- Beast
- Sara (default)
```

---

### 3. submagic_create_project

**Purpose:** Create new video project with AI captions and effects

**Input Parameters:**

**Required:**
- `title` (string, 1-100 chars) - Project title
- `language` (string, pattern: `^[a-z]{2}(-[A-Z]{2})?$`) - Language code
- `video_url` (string) - Public URL to video file

**Optional:**
- `template_name` (string) - Template for styling
- `user_theme_id` (string) - Custom theme UUID (mutually exclusive with template_name)
- `webhook_url` (string) - Completion notification URL
- `dictionary` (array[string], max 100) - Custom words for transcription
- `magic_zooms` (boolean, default: true) - Enable AI zooms
- `magic_brolls` (boolean, default: true) - Enable auto B-rolls
- `magic_brolls_percentage` (integer, 0-100, default: 75) - B-roll coverage percentage
- `remove_silence_pace` (string, enum: natural|fast|extra-fast, default: natural) - Silence removal speed
- `remove_bad_takes` (boolean, default: true) - Remove filler words

**Validation:**
- Cannot use both `template_name` and `user_theme_id`
- Language must match pattern
- Percentage must be 0-100

**Returns:**
- Project ID (UUID)
- Initial status
- Applied settings

**Rate Limit:** 500 requests/hour

**API Endpoint:** `POST /projects`

**Processing Time:** 2-10 minutes

**Use Case:** Primary tool for video processing with AI features

---

### 4. submagic_get_project

**Purpose:** Get project details and processing status

**Input Parameters:**
- `project_id` (string, required) - UUID of project

**Returns:**
- Complete project information
- Status: processing|completed|failed|queued
- Download URLs (when completed)
- Applied settings and features

**Rate Limit:** 500 requests/hour

**API Endpoint:** `GET /projects/{project_id}`

**Use Case:** Check processing status, get download URL for completed videos

**Status Values:**
- `processing` - Video being transcribed/edited
- `completed` - Ready to export/download
- `failed` - Processing error occurred
- `queued` - Waiting to start

---

### 5. submagic_update_project

**Purpose:** Update project settings post-creation (editing only, not AI toggles)

**Input Parameters:**
- `project_id` (string, required) - Project UUID

**Optional Updates:**
- `remove_silence_pace` (string, enum: natural|fast|extra-fast) - Adjust silence removal
- `remove_bad_takes` (boolean) - Enable/disable filler word removal (adds 1-2 min processing)
- `custom_broll_items` (array) - Insert custom B-roll clips
  - Each item: `{startTime: float, endTime: float, userMediaId: string}`

**Returns:**
- Updated project information
- Update confirmation

**Rate Limit:** 100 requests/hour

**API Endpoint:** `PUT /projects/{project_id}`

**Important Notes:**
- `magicZooms` and `magicBrolls` can ONLY be set during creation, NOT updated
- Changes require re-exporting project to apply
- `remove_bad_takes` processing takes 1-2 minutes

**Use Case:** Refine video after initial processing, add custom B-roll clips

---

### 6. submagic_export_project

**Purpose:** Export/render completed project video

**Input Parameters:**
- `project_id` (string, required) - Project UUID

**Optional:**
- `fps` (integer, 1-60) - Frames per second (default: project original or 30)
- `width` (integer, 100-4000) - Video width pixels (default: project original or 1080)
- `height` (integer, 100-4000) - Video height pixels (default: project original or 1920)
- `webhook_url` (string) - Export completion notification URL

**Returns:**
- Export status
- Processing confirmation

**Rate Limit:** 500 requests/hour

**API Endpoint:** `POST /projects/{project_id}/export`

**Prerequisites:** Project status must be "completed"

**Use Case:** Download final rendered video with custom dimensions

**Common Export Presets:**
- TikTok/Reels: 1080x1920 (9:16)
- Instagram Square: 1080x1080 (1:1)
- YouTube: 1920x1080 (16:9)
- Instagram Portrait: 1080x1350 (4:5)

---

### 7. submagic_create_magic_clips

**Purpose:** Generate viral short-form clips from YouTube video with AI

**Input Parameters:**

**Required:**
- `title` (string, 1-100 chars) - Clips project title
- `youtube_url` (string) - YouTube video URL
- `language` (string, pattern: `^[a-z]{2,10}(_[a-z]{2})?$`) - Language for captions

**Optional:**
- `webhook_url` (string) - Completion notification URL
- `user_theme_id` (string) - Custom branded theme UUID
- `min_clip_length` (integer, 15-300, default: 15) - Minimum clip duration seconds
- `max_clip_length` (integer, 15-300, default: 60) - Maximum clip duration seconds

**Validation:**
- `min_clip_length` must be <= `max_clip_length`

**Returns:**
- Magic clips project ID
- Generation status
- AI analysis confirmation

**Rate Limit:** 500 requests/hour

**API Endpoint:** `POST /projects/magic-clips`

**Processing Time:** 5-15 minutes

**Use Case:** Repurpose long-form YouTube content into platform-specific viral clips

**AI Features:**
- Identifies most engaging moments
- Finds natural cut points
- Auto-applies captions and styling
- Optimizes for social media algorithms

---

## Rate Limits Summary

| Operation Type | Rate Limit | Tools |
|---------------|------------|-------|
| Lightweight | 1000 req/hour | list_languages, list_templates |
| Standard | 500 req/hour | create_project, get_project, export_project, create_magic_clips |
| Update | 100 req/hour | update_project |

**Rate Limit Response:** HTTP 429 with descriptive error message

---

## Authentication & Error Handling

### Authentication

**Method:** API Key in header

**Header:** `x-api-key: sk-your-api-key-here`

**Environment Variable:** `SUBMAGIC_API_KEY`

**Error Response (401):**
```json
{
  "error": "Authentication failed",
  "message": "Invalid API key. Check your SUBMAGIC_API_KEY environment variable."
}
```

### Error Handling Patterns

The server provides comprehensive error handling with:

1. **Validation Errors** - Pydantic model validation before API call
2. **HTTP Errors** - Status code handling (401, 429, 4xx, 5xx)
3. **Timeout Errors** - 120 second timeout with helpful message
4. **Network Errors** - Connection issues with troubleshooting suggestions

**Error Response Format:**
```json
{
  "error": "Error category",
  "message": "Detailed error description",
  "suggestion": "How to resolve the issue"
}
```

---

## Request/Response Flow

### Typical Workflow

```
1. List Languages → Get "en" 
   ↓
2. List Templates → Choose "Hormozi 2"
   ↓
3. Create Project → Get project_id
   ↓
4. Poll Get Project (every 30-60s) → Wait for status="completed"
   ↓
5. (Optional) Update Project → Adjust settings
   ↓
6. Export Project → Trigger render
   ↓
7. Poll Get Project → Get download URL
```

### Magic Clips Workflow

```
1. List Languages → Get language code
   ↓
2. Create Magic Clips → Provide YouTube URL
   ↓
3. Poll Get Project (every 60s) → Wait 5-15 minutes
   ↓
4. Get Clips → Each clip has individual download URL
```

---

## Data Models (Pydantic)

### CreateProjectInput
- Validates all input parameters
- Ensures template/theme exclusivity
- Pattern matching for language codes
- Range validation for percentages

### GetProjectInput
- Simple UUID validation

### UpdateProjectInput
- Optional fields only
- Array validation for custom B-roll items
- Caution: magicZooms/magicBrolls NOT updatable

### ExportProjectInput
- Range validation (fps: 1-60, dimensions: 100-4000)
- Optional parameters with sensible defaults

### CreateMagicClipsInput
- Duration validation (15-300 seconds)
- Min/max relationship validation
- YouTube URL format (not strictly validated server-side)

---

## Integration Notes

### Async Operations

All tools are **async** and use `httpx.AsyncClient` for non-blocking I/O.

**Timeout:** 120 seconds per request

### Truncation

**Character Limit:** 25,000 characters per response

Responses exceeding this limit are truncated with ellipsis to ensure MCP protocol compatibility.

### Formatting

All responses formatted as **Markdown** for LLM consumption with:
- Clear section headers
- Status indicators (✓, ✗, ⏳, ❌)
- Next steps guidance
- Pro tips and recommendations

---

## Testing

**Test Suite:** `tests/test_server.py`

**Tests:**
1. API key loading
2. Tool registration (7 tools)
3. Live API call to list_languages
4. Live API call to list_templates

**Run Tests:**
```bash
python tests/test_server.py
```

**Prerequisites:** 
- Valid `SUBMAGIC_API_KEY` in environment or `.env` file

---

## Limitations

### API Limitations (from Submagic API)

- Videos must be publicly accessible URLs
- Maximum file size: 2GB
- Maximum duration: 2 hours
- Supported formats: MP4, MOV
- `remove_bad_takes` adds 1-2 minutes processing time
- Some dashboard features not available via API (see `docs/API_LIMITATIONS_DISCOVERED.md`)

### Update Restrictions

**Cannot Update After Creation:**
- `magicZooms` - Must be set during project creation
- `magicBrolls` - Must be set during project creation
- `template_name` / `user_theme_id` - Cannot be changed

**Can Update:**
- `remove_silence_pace`
- `remove_bad_takes`
- `custom_broll_items` (add/modify custom B-rolls)

---

## Version

**MCP Server Version:** 1.1.0

**API Version:** v1

**MCP Protocol:** stdio transport

**Last Updated:** 2025-11-21

