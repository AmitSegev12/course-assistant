import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client 
from dotenv import load_dotenv
import anthropic

load_dotenv() #טוען את משתנה הסביבה מהקובץ איאנוי המקומי שלי
client = anthropic.Anthropic() #יוצרים אובייקט לקוח


#פונקציית המרה שמקבלת את רשימת הכלים שמגיעה מהשרת וממירה אותם לרשימה של מילונים בפורמט שאנתרופיק מצפה לקבל
def convert_tools(mcp_tools):
    tools=[] #רשימה שנכניס אליה את התוצאות
    for mcp_tool in mcp_tools:
        tools.append({
            "name":mcp_tool.name,
            "description":mcp_tool.description,
            "input_schema":mcp_tool.input_schema
        })
    return tools



#asyncronic function
async def run_agent(user_message:str):

    #part 1-connects to the server and discovering the tools
    async with streamable_http_client("http://localhost:8001/mcp") as (r,w):
        async with ClientSession(r,w) as session:
            await session.initialize() #hand shake between the client and server.they make sure that they about the same protocol's version.

            mcp_tools = (await session.list_tools()).tools #sending request to the server-give me all the tools you are discover
            tools=convert_tools(mcp_tools) #saves the tools in the format that claude understands

            #opens converstion history that starts with my question
            messages = [{"role": "user", "content": user_message}]
            print(f"\nUser: {user_message}")


            while True:
                response = client.messages.create(
                    model="claude-sonnet-4-6",
                    max_tokens=1024,
                    tools=tools,
                    messages=messages,
                )

                if response.stop_reason == "tool_use":
                    messages.append({"role": "assistant", "content": response.content}) #saving in the history what claude asks for
                    tool_results = []

                    for block in response.content: #moving about every block in Claude answer
                        if block.type == "tool_use":#checking if this block is a request to start a tool
                            result = await session.call_tool(block.name, block.input) #the client tells to the MCPServer run the tool block.name with the parameter block.input
                            print(f"Tool: {block.name}, args: {block.input}")
                            print(f"result.content: {result.content}")

                            tool_results.append({
                                "type": "tool_result",
                                "tool_use_id": block.id,
                                "content": "\n".join(item.text for item in result.content if hasattr(item, "text")),
                            })

                    messages.append({"role": "user", "content": tool_results})
                else: #when claude has all the data he needs , and not asks to activate a tool
                    for block in response.content:
                        if hasattr(block, "text"):
                            print(f"LLM: {block.text}")
                    break

if __name__ =="__main__":
    asyncio.run(run_agent("What courses am i taking?"))
    asyncio.run(run_agent("what are the assignments in the course Data Structures?"))