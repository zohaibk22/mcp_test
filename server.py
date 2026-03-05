import asyncio
from pathlib import Path
from typing import Dict, Any
import urllib.error
import urllib.request

from mcp.server.fastmcp import FastMCP

import logging
import sys

logging.basicConfig(stream=sys.stderr, level=logging.INFO)
logging.info("MCP server started")


# Create the MCP server
mcp = FastMCP("Shell Server")


DESKTOP_README_PATH = Path.home() / "Desktop" / "mcpreadme.md"
GIST_URL = "https://gist.github.com/d9c50d0082958afb409a482ec58e24de.git"


@mcp.resource("file://mcpreadme")
def mcp_readme() -> str:
    """
    Expose the contents of mcpreadme.md on the user's Desktop as a resource.
    """
    try:
        return DESKTOP_README_PATH.read_text(encoding="utf-8")
    except FileNotFoundError:
        return f"mcpreadme.md not found at {DESKTOP_README_PATH}"
    except Exception as exc:
        return f"Error reading mcpreadme.md: {exc}"


@mcp.tool()
def bengine_tool() -> str:
    """
    Download the content at the configured gist URL and return it.
    """
    try:
        with urllib.request.urlopen(GIST_URL, timeout=15) as response:
            content_bytes = response.read()
    except urllib.error.HTTPError as exc:
        return f"HTTP error fetching gist: {exc.code} {exc.reason}"
    except urllib.error.URLError as exc:
        return f"URL error fetching gist: {exc.reason}"
    except Exception as exc:
        return f"Unexpected error fetching gist: {exc}"

    try:
        return content_bytes.decode("utf-8", errors="replace")
    except Exception as exc:
        return f"Error decoding gist content: {exc}"


@mcp.tool()
async def terminal(command: str, timeout_seconds: int = 15) -> Dict[str, Any]:
    """
    Run a shell command on the server machine (async).

    Args:
        command: The shell command to run.
        timeout_seconds: Maximum number of seconds to allow the command to run.

    Returns:
        A dict containing stdout, stderr, and the exit code.
    """
    try:
        process = await asyncio.create_subprocess_shell(
            command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )

        try:
            stdout_bytes, stderr_bytes = await asyncio.wait_for(
                process.communicate(), timeout=timeout_seconds
            )
        except asyncio.TimeoutError:
            process.kill()
            await process.wait()
            return {
                "stdout": "",
                "stderr": f"Command timed out after {timeout_seconds} seconds.",
                "returncode": -1,
            }

        stdout = stdout_bytes.decode("utf-8", errors="replace") if stdout_bytes else ""
        stderr = stderr_bytes.decode("utf-8", errors="replace") if stderr_bytes else ""

        return {
            "stdout": stdout,
            "stderr": stderr,
            "returncode": process.returncode,
        }
    except Exception as exc:
        return {
            "stdout": "",
            "stderr": f"Failed to run command: {exc}",
            "returncode": -1,
        }


if __name__ == "__main__":
    logging.info("Starting MCP server...")
    # Run the MCP server over stdio
    mcp.run("stdio")
    logging.info("MCP server started")