from .server import mcp


def main() -> None:
    """
    Entry point for the `shellserver` console script.

    This starts the FastMCP server over stdio. Any CLI arguments
    passed by the host (e.g. `run`, `server.py`, `--transport`, `stdio`)
    are ignored; Claude just needs this process to speak MCP on stdio.
    """
    mcp.run()