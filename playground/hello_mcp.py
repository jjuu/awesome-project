from mcp.server.fastmcp import FastMCP

# 创建 MCP Server
mcp = FastMCP("hello-world")


@mcp.tool()
def hello(name: str = "world") -> str:
    """
    Say hello to someone.
    """
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run()

