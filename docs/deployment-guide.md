# Deployment Guide

This guide details how to deploy the Submagic MCP Server to production using Railway and integrate it with Composio (Rube).

## Prerequisites

- A [Railway](https://railway.app) account
- A [Composio](https://composio.dev) account
- A GitHub repository with this code

## Step 1: Deploy to Railway

1. **Connect GitHub Repo:**
   - In Railway dashboard, click "New Project" -> "Deploy from GitHub repo"
   - Select this repository.

2. **Configure Environment Variables:**
   - Add the following variable in Railway:
     - `SUBMAGIC_API_KEY`: Your Submagic API key (sk_...)
     - `LOG_LEVEL`: INFO

3. **Verify Deployment:**
   - Railway will auto-detect the `Dockerfile` and build.
   - Once deployed, copy the **public URL** of your Railway service (e.g., `https://submagic-mcp-production.up.railway.app`).
   - Note: The SSE endpoint is at `/sse`. So your MCP Server URL is `https://.../sse`.

## Step 2: Register with Composio (Rube)

To use this server with Claude via Rube, you need to register your hosted MCP server.

1. **Using Composio CLI:**
   ```bash
   composio add mcp-server -u https://your-railway-app.up.railway.app/sse
   ```

2. **Or Update Claude Config directly:**
   - Open `claude_desktop_config.json`
   - Add:
     ```json
     "submagic-mcp": {
       "command": "npx",
       "args": ["-y", "@composio/rube", "--server-url", "https://your-railway-app.up.railway.app/sse"]
     }
     ```

## Step 3: Test in Claude

1. **Restart Claude Desktop.**
2. **Ask:** "List supported languages for Submagic"
3. It should execute the tool on your Railway server.

## Troubleshooting

- **Server crashing?** Check Railway logs. Ensure `SUBMAGIC_API_KEY` is set.
- **Tools not showing?** Verify the SSE URL. It must end in `/sse` for FastMCP servers served via uvicorn/sse_app.
- **Auth errors?** Check your Submagic API key validity.
