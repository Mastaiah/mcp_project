import asyncio # Import the asyncio library for asynchronous prorgramming
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async def main():
    async with streamablehttp_client("http://localhost:8050/mcp") as (read_stream, write_stream, _): #Will through an error if we miss to specify underscore
        async with ClientSession(read_stream, write_stream) as session:  
            await session.initialize()
            
            tool_result = await session.list_tools()
            print("Available tools:")
            for tool in tool_result.tools:
                print(f"{tool.name} : {tool.description}")

            result = await session.call_tool(name = tool.name , arguments = {"name" : "Niranjan"})
            print(f"{result.content[0].text}")
            
            
if __name__ == "__main__":
    asyncio.run(main())