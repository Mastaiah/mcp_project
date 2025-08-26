from mcp.server.fastmcp import FastMCP

# Create an MCP server
app = FastMCP(
    name="MCP Project",
    host="localhost",
    port=8050
)

@app.tool()
def greeting(name:str) -> str:
    """
    A simple greeting tool.
    """
    return f"Hello, {name}! Welcome to the MCP Project."

if __name__ == "__main__":
    # transport = "stdio"
    # if transport == "stdio":
         app.run(transport="stdio")
    # elif transport == "sse":
    #     app.run(transport="sse")
    # elif transport == "streamable-http":
    #    app.run(transport="streamable-http")
    # else:
    #     print("Unsupported transport type.")