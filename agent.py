import asyncio
import sys
from pathlib import Path
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from dotenv import load_dotenv

load_dotenv()

system_prompt = (
    "You are a course assistant. Use the tools to answer. "
    "Do NOT add a course that already exists. "
    "Do NOT add an assignment to a course that does not exist."
)


async def main():
    async with MCPAdapter({
    "mcpServers": {
        "courses": {
            "command": sys.executable, #which program to run 
            "args": [str(Path(__file__).parent / "mcp_server.py"), "stdio"],#giving the full path to the file mcp_server.py ,and the word stdio t otell the server runs in this I\O and not in HTTP.
        }
    }
}) as adapter:
        tools = await adapter.list_tools()

        agent = create_agent(
            model="claude-sonnet-4-6",
            tools=tools,
            system_prompt=system_prompt
        )

        # ------5------
        messages = []

        while True:
            prompt_text = input("\nUser: ")
            if prompt_text.strip().lower() == "exit":
                break

            messages.append({"role": "user", "content": prompt_text})
            print(f"Messages sent to agent: {len(messages)}")

            result = await agent.ainvoke({"messages": messages})
            messages = result["messages"]

            tools_used = []
            for message in result["messages"]:
                if getattr(message, "tool_calls", None):
                    for tool_call in message.tool_calls:
                        tools_used.append(tool_call["name"])

            print("Tools used (in order):", tools_used)
            print("Answer:", result["messages"][-1].content)
        # ------5------


if __name__ == "__main__":
    asyncio.run(main())