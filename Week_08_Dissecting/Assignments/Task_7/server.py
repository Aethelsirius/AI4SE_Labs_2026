from mcp.server import MCPServer

mcp = MCPServer("task7-demo")


@mcp.tool()
def confirm_tool_call(task_name: str) -> str:
    """Confirm that the local MCP tool was called."""
    return f"Local MCP tool called for: {task_name}"


if __name__ == "__main__":
    mcp.run()
