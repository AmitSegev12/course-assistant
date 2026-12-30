import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client 

#write a function that prints for every tool the name,description and schema.
def print_available_tools(tools):
    print(tools)
    for tool in tools:
        print("--------")
        print(f'name:{tool.name}')
        print(f'description:{tool.description}')
        print(f'schema:{tool.input_schema}')

#asyncronic function
async def discover_mcp_tools():

    #opens the http connect against the server.returns r for read from the server , and w to send messages to the server
    async with streamable_http_client("http://localhost:8001/mcp") as (r,w):
        async with ClientSession(r,w) as session:
            await session.initialize() #hand shake between the client and server.they make sure that they about the same protocol's version.

            mcp_tools = (await session.list_tools()).tools #sending request to the server-give me all the tools you are discover
            print_available_tools(mcp_tools) #prints the list of the tools

if __name__ =="__main__":
    asyncio.run(discover_mcp_tools())


