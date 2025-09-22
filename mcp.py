from fastmcp import FastMCP

mcp = FastMCP("MeetDeal MCP")

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool
def greet(name: str) -> str:
    return f"Hello, {name}!"

if __name__ == "__main__":
    # mcp.run()
    mcp.run(transport="http", port=8000)
