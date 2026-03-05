## Shell MCP Server

This is a minimal MCP server built with the Python `mcp` SDK.  
It exposes a single tool called `terminal` that can run shell commands on the host machine.

### Requirements

- Python 3.11+
- `uv` (for dependency management)

Dependencies are defined in `pyproject.toml`:

- `mcp[cli]` (for the MCP server and CLI)

### Install dependencies

From the project root:

```bash
uv sync
```

### Running the server

You can run the server with the MCP CLI:

```bash
mcp dev server.py
```

This starts the MCP server over stdio so you can inspect and test it with the MCP Inspector or compatible clients.

### Exposed tools

- **`terminal`**
  - **Description**: Run a shell command on the server machine.
  - **Parameters**:
    - `command` (`str`): The shell command to execute.
    - `timeout_seconds` (`int`, optional, default `15`): Maximum time allowed for the command.
  - **Returns**: A JSON object:
    - `stdout` (`str`): Captured standard output.
    - `stderr` (`str`): Captured standard error (including timeout message if applicable).
    - `returncode` (`int`): Process exit code (`0` for success, non-zero for errors).

### Notes

- This server is intentionally simple and does not enforce additional security or sandboxing around shell commands.
- Be careful when invoking `terminal` in real environments; only run commands you trust.

