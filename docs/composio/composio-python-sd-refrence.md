# Composio Python SDK Reference

This is the comprehensive SDK reference for the Composio Python SDK.

## Main SDK Class

The main entry point for the Composio SDK.

`<a id="composio.Composio"></a>`

### `composio.Composio`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/sdk.py#L52)

```python
composio.Composio(provider: TProvider = <composio.core.provider._openai.OpenAIProvider object at 0x7fc54de2da90>, **kwargs: te.Unpack[SDKConfig])
```

Composio SDK for Python.

## Core Models

### Tools

`<a id="composio.core.models.Tools"></a>`

### `composio.core.models.Tools`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/tools.py#L48)

```python
composio.core.models.Tools(client: HttpClient, provider: TProvider, file_download_dir: t.Optional[str] = None, toolkit_versions: t.Optional[ToolkitVersionParam] = None)
```

Tools class definition

This class is used to manage tools in the Composio SDK.
It provides methods to list, get, and execute tools.

`<a id="composio.core.models.Tools.execute"></a>`

#### `execute`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/tools.py#L379)

```python
execute(slug: str, arguments: t.Dict, connected_account_id: t.Optional[str] = None, custom_auth_params: t.Optional[tool_execute_params.CustomAuthParams] = None, custom_connection_data: t.Optional[tool_execute_params.CustomConnectionData] = None, user_id: t.Optional[str] = None, text: t.Optional[str] = None, version: t.Optional[str] = None, dangerously_skip_version_check: t.Optional[bool] = None, modifiers: t.Optional[Modifiers] = None)
```

Execute a tool with the provided parameters.

This method calls the Composio API or a custom tool handler to execute
the tool and returns the response. It automatically determines whether
to use a custom tool or a Composio API tool based on the slug.

| Parameter                          | Description                                                                                                      |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `slug`                           | The slug of the tool to execute                                                                                  |
| `arguments`                      | The arguments to pass to the tool                                                                                |
| `connected_account_id`           | The ID of the connected account to use for the tool                                                              |
| `custom_auth_params`             | The custom auth params to use for the tool                                                                       |
| `custom_connection_data`         | The custom connection data to use for the tool, takes priority over custom_auth_params                           |
| `user_id`                        | The ID of the user to execute the tool for                                                                       |
| `text`                           | The text to pass to the tool                                                                                     |
| `version`                        | The version of the tool to execute (overrides the SDK-level toolkit versions for this execution)                 |
| `dangerously_skip_version_check` | Skip the version check for 'latest' version. This might cause unexpected behavior when new versions are released |
| `modifiers`                      | The modifiers to apply to the tool                                                                               |

**Returns:** The response from the tool.

`<a id="composio.core.models.Tools.get"></a>`

#### `get`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/tools.py#L262)

```python
get(user_id: str, slug: t.Optional[str] = None, tools: t.Optional[list[str]] = None, search: t.Optional[str] = None, toolkits: t.Optional[list[str]] = None, scopes: t.Optional[t.List[str]] = None, modifiers: t.Optional[Modifiers] = None, limit: t.Optional[int] = None)
```

Get a tool or list of tools based on the provided arguments.

`<a id="composio.core.models.Tools.get_raw_composio_tool_by_slug"></a>`

#### `get_raw_composio_tool_by_slug`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/tools.py#L95)

```python
get_raw_composio_tool_by_slug(slug: str)
```

Returns schema for the given tool slug.

`<a id="composio.core.models.Tools.get_raw_composio_tools"></a>`

#### `get_raw_composio_tools`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/tools.py#L110)

```python
get_raw_composio_tools(tools: t.Optional[list[str]] = None, search: t.Optional[str] = None, toolkits: t.Optional[list[str]] = None, scopes: t.Optional[t.List[str]] = None, limit: t.Optional[int] = None)
```

Get a list of tool schemas based on the provided filters.

`<a id="composio.core.models.Tools.proxy"></a>`

#### `proxy`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/tools.py#L495)

```python
proxy(endpoint: str, method: t.Literal['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'HEAD'], body: t.Optional[object] = None, connected_account_id: t.Optional[str] = None, parameters: t.Optional[t.List[tool_proxy_params.Parameter]] = None, custom_connection_data: t.Optional[tool_proxy_params.CustomConnectionData] = None)
```

Proxy a tool call to the Composio API

### Toolkits

`<a id="composio.core.models.Toolkits"></a>`

### `composio.core.models.Toolkits`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/toolkits.py#L26)

```python
composio.core.models.Toolkits(client: HttpClient)
```

Toolkits are a collectiono of tools that can be used to perform various tasks.
They're conceptualized as a set of tools. Ex: Github toolkit can perform
Github actions via its collection of tools. This is a replacement of the
`apps` concept in the earlier versions of the SDK.

`<a id="composio.core.models.Toolkits.authorize"></a>`

#### `authorize`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/toolkits.py#L114)

```python
authorize(user_id: str, toolkit: str)
```

Authorize a user to a toolkit

If auth config is not found, it will be created using composio managed auth.

| Parameter   | Description                          |
| ----------- | ------------------------------------ |
| `user_id` | The ID of the user to authorize      |
| `toolkit` | The slug of the toolkit to authorize |

**Returns:** The connection request.

`<a id="composio.core.models.Toolkits.get_auth_config_creation_fields"></a>`

#### `get_auth_config_creation_fields`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/toolkits.py#L161)

```python
get_auth_config_creation_fields(toolkit: str, auth_scheme: AuthSchemeL, required_only: bool = False)
```

Get the required property for a given toolkit and auth scheme.

`<a id="composio.core.models.Toolkits.get_connected_account_initiation_fields"></a>`

#### `get_connected_account_initiation_fields`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/toolkits.py#L131)

```python
get_connected_account_initiation_fields(toolkit: str, auth_scheme: AuthSchemeL, required_only: bool = False)
```

Get the required property for a given toolkit and auth scheme.

`<a id="composio.core.models.Toolkits.list"></a>`

#### `list`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/toolkits.py#L40)

```python
list(category: t.Optional[str] = None, cursor: t.Optional[str] = None, is_local: t.Optional[bool] = None, limit: t.Optional[float] = None, sort_by: t.Optional[t.Literal['usage', 'alphabetically']] = None, managed_by: t.Optional[t.Literal['composio', 'all', 'project']] = None)
```

List all toolkits.

`<a id="composio.core.models.Toolkits.list_categories"></a>`

#### `list_categories`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/toolkits.py#L89)

List all categories of toolkits.

### Connected Accounts

`<a id="composio.core.models.ConnectedAccounts"></a>`

### `composio.core.models.ConnectedAccounts`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/connected_accounts.py#L300)

```python
composio.core.models.ConnectedAccounts(client: HttpClient)
```

Manage connected accounts.

This class is used to manage connected accounts in the Composio SDK.
These are used to authenticate with third-party services.

`<a id="composio.core.models.ConnectedAccounts.initiate"></a>`

#### `initiate`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/connected_accounts.py#L341)

```python
initiate(user_id: str, auth_config_id: str, callback_url: t.Optional[str] = None, allow_multiple: bool = False, config: t.Optional[connected_account_create_params.ConnectionState] = None)
```

Compound function to create a new connected account. This function creates
a new connected account and returns a connection request.

Users can then wait for the connection to be established using the
`wait_for_connection` method.

| Parameter          | Description                                                                    |
| ------------------ | ------------------------------------------------------------------------------ |
| `user_id`        | The user ID to create the connected account for                                |
| `auth_config_id` | The auth config ID to create the connected account for                         |
| `callback_url`   | Callback URL to use for OAuth apps                                             |
| `config`         | The configuration to create the connected account with                         |
| `allow_multiple` | Whether to allow multiple connected accounts for the same user and auth config |

**Returns:** The connection request.

`<a id="composio.core.models.ConnectedAccounts.link"></a>`

#### `link`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/connected_accounts.py#L399)

```python
link(user_id: str, auth_config_id: str, callback_url: t.Optional[str] = None)
```

Create a Composio Connect Link for a user to connect their account to a given auth config.

This method will return an external link which you can use for the user to connect their account.

| Parameter          | Description                                                   |
| ------------------ | ------------------------------------------------------------- |
| `user_id`        | The external user ID to create the connected account for      |
| `auth_config_id` | The auth config ID to create the connected account for        |
| `callback_url`   | The URL to redirect the user to post connecting their account |

**Returns:** Connection request object.

`<a id="composio.core.models.ConnectedAccounts.wait_for_connection"></a>`

#### `wait_for_connection`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/connected_accounts.py#L458)

```python
wait_for_connection(id: str, timeout: t.Optional[float] = None)
```

Wait for connected account with given ID to be active

### Auth Configs

`<a id="composio.core.models.AuthConfigs"></a>`

### `composio.core.models.AuthConfigs`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/auth_configs.py#L18)

```python
composio.core.models.AuthConfigs(client: HttpClient)
```

Manage authentication configurations.

`<a id="composio.core.models.AuthConfigs.create"></a>`

#### `create`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/auth_configs.py#L42)

```python
create(toolkit: str, options: auth_config_create_params.AuthConfig)
```

Create a new auth config

| Parameter   | Description                                |
| ----------- | ------------------------------------------ |
| `toolkit` | The toolkit to create the auth config for  |
| `options` | The options to create the auth config with |

**Returns:** The created auth config.

`<a id="composio.core.models.AuthConfigs.delete"></a>`

#### `delete`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/auth_configs.py#L104)

```python
delete(nanoid: str)
```

Deletes an existing authentication configuration.

| Parameter  | Description                         |
| ---------- | ----------------------------------- |
| `nanoid` | The ID of the auth config to delete |

**Returns:** The deleted auth config.

`<a id="composio.core.models.AuthConfigs.disable"></a>`

#### `disable`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/auth_configs.py#L135)

```python
disable(nanoid: str)
```

Disables an existing authentication configuration.

| Parameter  | Description                          |
| ---------- | ------------------------------------ |
| `nanoid` | The ID of the auth config to disable |

**Returns:** The disabled auth config.

`<a id="composio.core.models.AuthConfigs.enable"></a>`

#### `enable`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/auth_configs.py#L126)

```python
enable(nanoid: str)
```

Enables an existing authentication configuration.

| Parameter  | Description                         |
| ---------- | ----------------------------------- |
| `nanoid` | The ID of the auth config to enable |

**Returns:** The enabled auth config.

`<a id="composio.core.models.AuthConfigs.get"></a>`

#### `get`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/auth_configs.py#L56)

```python
get(nanoid: str)
```

Retrieves a specific authentication configuration by its ID

| Parameter  | Description                           |
| ---------- | ------------------------------------- |
| `nanoid` | The ID of the auth config to retrieve |

**Returns:** The retrieved auth config.

`<a id="composio.core.models.AuthConfigs.list"></a>`

#### `list`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/auth_configs.py#L23)

```python
list(**query: te.Unpack[auth_config_list_params.AuthConfigListParams])
```

Lists authentication configurations based on provided filter criteria.

`<a id="composio.core.models.AuthConfigs.update"></a>`

#### `update`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/auth_configs.py#L78)

```python
update(nanoid: str, options: auth_config_update_params.AuthConfigUpdateParams)
```

Updates an existing authentication configuration.

This method allows you to modify properties of an auth config such as credentials,
scopes, or tool restrictions. The update type (custom or default) determines which
fields can be updated.

| Parameter   | Description                                |
| ----------- | ------------------------------------------ |
| `nanoid`  | The ID of the auth config to update        |
| `options` | The options to update the auth config with |

**Returns:** The updated auth config.

### Triggers

`<a id="composio.core.models.Triggers"></a>`

### `composio.core.models.Triggers`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/triggers.py#L626)

```python
composio.core.models.Triggers(client: HttpClient, toolkit_versions: t.Optional[ToolkitVersionParam] = None)
```

Triggers (instance) class

`<a id="composio.core.models.Triggers.create"></a>`

#### `create`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/triggers.py#L743)

```python
create(slug: str, user_id: t.Optional[str] = None, connected_account_id: t.Optional[str] = None, trigger_config: t.Optional[t.Dict[str, t.Any]] = None)
```

Create a trigger instance

| Parameter                | Description                      |
| ------------------------ | -------------------------------- |
| `slug`                 | The slug of the trigger          |
| `connected_account_id` | The ID of the connected account  |
| `trigger_config`       | The configuration of the trigger |

**Returns:** The trigger instance

`<a id="composio.core.models.Triggers.get_type"></a>`

#### `get_type`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/triggers.py#L659)

```python
get_type(slug: str)
```

Get a trigger type by its slug
Uses the global toolkit version provided when initializing composio instance to fetch trigger for specific toolkit version

| Parameter | Description                  |
| --------- | ---------------------------- |
| `slug`  | The slug of the trigger type |

**Returns:** The trigger type

`<a id="composio.core.models.Triggers.list"></a>`

#### `list`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/triggers.py#L703)

```python
list(cursor: t.Optional[str] = None, limit: t.Optional[int] = None, toolkit_slugs: t.Optional[list[str]] = None)
```

List all the trigger types.

| Parameter         | Description                                   |
| ----------------- | --------------------------------------------- |
| `cursor`        | The cursor for pagination                     |
| `limit`         | The maximum number of trigger types to return |
| `toolkit_slugs` | Filter by toolkit slugs                       |

**Returns:** The list of trigger types

`<a id="composio.core.models.Triggers.list_active"></a>`

#### `list_active`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/triggers.py#L671)

```python
list_active(trigger_ids: t.Optional[list[str]] = None, trigger_names: t.Optional[list[str]] = None, auth_config_ids: t.Optional[list[str]] = None, connected_account_ids: t.Optional[list[str]] = None, show_disabled: t.Optional[bool] = None, limit: t.Optional[int] = None, page: t.Optional[int] = None)
```

List all active triggers

| Parameter                 | Description                                |
| ------------------------- | ------------------------------------------ |
| `trigger_ids`           | List of trigger IDs to filter by           |
| `trigger_names`         | List of trigger names to filter by         |
| `auth_config_ids`       | List of auth config IDs to filter by       |
| `connected_account_ids` | List of connected account IDs to filter by |
| `show_disabled`         | Whether to show disabled triggers          |
| `limit`                 | Limit the number of triggers to return     |
| `page`                  | Page number to return                      |

**Returns:** List of active triggers

`<a id="composio.core.models.Triggers.subscribe"></a>`

#### `subscribe`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/triggers.py#L797)

```python
subscribe(timeout: float = 15.0)
```

Subscribe to a trigger and receive trigger events.

| Parameter   | Description                                                |
| ----------- | ---------------------------------------------------------- |
| `timeout` | The timeout to wait for the subscription to be established |

**Returns:** The trigger subscription handler.

## Decorators

### before_execute

`<a id="composio.before_execute"></a>`

#### `composio.before_execute`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/_modifiers.py#L169)

```python
composio.before_execute(modifier: t.Optional[BeforeExecute] = None, tools: t.Optional[t.List[str]] = None, toolkits: t.Optional[t.List[str]] = None)
```

### after_execute

`<a id="composio.after_execute"></a>`

#### `composio.after_execute`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/_modifiers.py#L130)

```python
composio.after_execute(modifier: t.Optional[AfterExecute] = None, tools: t.Optional[t.List[str]] = None, toolkits: t.Optional[t.List[str]] = None)
```

### schema_modifier

`<a id="composio.schema_modifier"></a>`

#### `composio.schema_modifier`

[View source](https://github.com/composiohq/composio/blob/next/python/composio/core/models/_modifiers.py#L208)

```python
composio.schema_modifier(modifier: t.Optional[SchemaModifier] = None, tools: t.Optional[t.List[str]] = None, toolkits: t.Optional[t.List[str]] = None)
```

## Cross References

The [Composio](/docs/composio/next/en/sdk-reference#composio.Composio) class is the main entry point for all SDK operations. It provides access to:

- `Tools` for tool management and execution
- `Toolkits` for toolkit operations
- `ConnectedAccounts` for managing authentication
- `Triggers` for webhook and event handling

When you call `Tools.execute`, it can use the [before_execute()](/docs/composio/next/en/sdk-reference#composio.before_execute) and [after_execute()](/docs/composio/next/en/sdk-reference#composio.after_execute) decorators to modify behavior.
