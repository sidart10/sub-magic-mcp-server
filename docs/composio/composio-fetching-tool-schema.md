---
title: Fetching tools and schemas
image:
  type: url
  value: 'https://og.composio.dev/api/og?title=Fetching%20tools%20and%20schemas'
keywords: 'fetch tool, filter tool, tool schema, tool types, inspect schema, raw tools'
subtitle: 'Fetch and filter tools, and inspect schemas'
hide-nav-links: false
---
Fetch specific tools, filter by permissions or search, and inspect schemas for type information. Tools are automatically formatted for your provider.

## Basic usage

<CodeGroup>
```python Python title="Python" maxLines=40 
tools = composio.tools.get(
    user_id,
    toolkits=["GITHUB"]
)
```
```typescript TypeScript title="TypeScript" maxLines=40 
const tools = await composio.tools.get(userId, {
  toolkits: ["GITHUB"]
});
```
</CodeGroup>

Returns top 20 tools by default. Tools require a `user_id` because they're scoped to authenticated accounts. See [User management](./user-management) and [Authentication](./authenticating-tools).

## Tool schemas

Inspect tool parameters and types without a user_id:

<CodeGroup>
```python Python title="Python" maxLines=40 
tool = composio.tools.get_raw_composio_tool_by_slug("GMAIL_SEND_EMAIL")
```
```typescript TypeScript title="TypeScript" maxLines=40 
const tool = await composio.tools.getRawComposioToolBySlug("GMAIL_SEND_EMAIL");
```
</CodeGroup>

Generate type-safe code for direct SDK execution with [`composio generate`](/docs/cli#generate-type-definitions). This creates TypeScript or Python types from tool schemas.

<Tip>
View tool parameters and schemas visually in the [Composio platform](https://platform.composio.dev). Navigate to any toolkit and select a tool to see its input/output parameters.
</Tip>

## Filtering tools

### By toolkit

Get tools from specific apps. Returns top 20 tools by default.

<CodeGroup>
```python Python title="Python" maxLines=40 
tools = composio.tools.get(
    user_id,
    toolkits=["GITHUB"],
    limit=5  # Get top 5 tools
)

# Same filter but without user_id (for schemas)

raw_tools = composio.tools.get_raw_composio_tools(
    toolkits=["GITHUB"],
    limit=5
)

```
```typescript TypeScript title="TypeScript" maxLines=40 
const limitedTools = await composio.tools.get(userId, {
  toolkits: ["GITHUB"],
  limit: 5  // Get top 5 tools
});

// Same filter but without userId (for schemas)
const rawTools = await composio.tools.getRawComposioTools({
  toolkits: ["GITHUB"],
  limit: 5
});

```

</CodeGroup>

### By name

Fetch specific tools when you know their names.

<CodeGroup>
```python Python title="Python" maxLines=40 
tools = composio.tools.get(
    user_id,
    tools=["GITHUB_CREATE_ISSUE", "GITHUB_CREATE_PULL_REQUEST"]
)

# Get schemas without user_id

raw_tools = composio.tools.get_raw_composio_tools(
    tools=["GITHUB_CREATE_ISSUE", "GITHUB_CREATE_PULL_REQUEST"]
)

```
```typescript TypeScript title="TypeScript" maxLines=40 
const specificTools = await composio.tools.get(userId, {
  tools: ["GITHUB_LIST_STARGAZERS", "GITHUB_STAR_A_REPOSITORY_FOR_THE_AUTHENTICATED_USER"]
});

// Get schemas without userId
const specificRawTools = await composio.tools.getRawComposioTools({
  tools: ["GITHUB_LIST_STARGAZERS", "GITHUB_STAR_A_REPOSITORY_FOR_THE_AUTHENTICATED_USER"]
});

```

</CodeGroup>

### By scopes

Filter OAuth tools by permission level. Only works with a single toolkit.

<CodeGroup>
```python Python title="Python" maxLines=40 
tools = composio.tools.get(
    user_id,
    toolkits=["GITHUB"],
    scopes=["write:org"]
)

```
```typescript TypeScript title="TypeScript" maxLines=40 
const scopedTools = await composio.tools.get(userId, {
  toolkits: ["GITHUB"],
  scopes: ["write:org"]
});

```

</CodeGroup>

### By search (experimental)

Find tools semantically.

<CodeGroup>
```python Python title="Python" maxLines=40 
tools = composio.tools.get(
    user_id,
    search="create calendar event"
)

# Search schemas without user_id

raw_tools = composio.tools.get_raw_composio_tools(
    search="create calendar event"
)

# Search within a specific toolkit

tools = composio.tools.get(
    user_id,
    search="issues",
    toolkits=["GITHUB"],
)

# Search toolkit schemas without user_id

raw_tools = composio.tools.get_raw_composio_tools(
    search="issues",
    toolkits=["GITHUB"]
)

```
```typescript TypeScript title="TypeScript" maxLines=40 
const searchResults = await composio.tools.get(userId, {
  search: "create google calendar event"
});

// Search schemas without userId
const searchRawTools = await composio.tools.getRawComposioTools({
  search: "create google calendar event"
});

// Search within a specific toolkit
const toolkitSearch = await composio.tools.get(userId, {
  search: "star a repository",
  toolkits: ["GITHUB"]
});

// Search toolkit schemas without userId
const toolkitSearchRaw = await composio.tools.getRawComposioTools({
  search: "star a repository",
  toolkits: ["GITHUB"]
});

```

</CodeGroup>

<Tip>
Use specific toolkit versions in production to prevent breaking changes. See [toolkit versioning](./toolkit-versioning).
</Tip>
