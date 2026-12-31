# ------4------
import asyncio
# ------4------
from langchain.agents import create_agent
# ------4------ (נמחק: from tools import get_today, get_courses, get_assignments, get_upcoming_deadlines, add_course, add_assignment, add_note)
from langchain.mcp import MCPAdapter
# ------4------
from dotenv import load_dotenv

load_dotenv()

system_prompt = (
    "You are a course assistant. Use the tools to answer. "
    "Do NOT add a course that already exists. "
    "Do NOT add an assignment to a course that does not exist."
)

test_prompts = [
    "What courses am I taking?",
    "Add the course Ethics, lecturer Dr. David Statter, 2 credits",
    "For the course Ethics, add an assignment 'Homework 1' due on 15.1, weight 10",
    "Add the course Ethics again",
    "For the course Operating Systems, add an assignment 'Exercise 1' due on 20.1, weight 5",
    "What is due in the upcoming month?",
]

# ------4------
async def main():
    async with MCPAdapter("http://localhost:8001/mcp") as adapter:
        tools = await adapter.list_tools()

        agent = create_agent(
            model="claude-sonnet-4-6",
            tools=tools,  # (נמחק: tools = [get_today, get_courses, get_assignments, get_upcoming_deadlines, add_course, add_assignment, add_note])
            system_prompt=system_prompt
        )

        for prompt_text in test_prompts:
            print(f"\nUser:{prompt_text}")
            result = await agent.ainvoke(  # (נמחק: result = agent.invoke(...))
                {"messages": [{"role": "user", "content": prompt_text}]}
            )

            tools_used = []
            for message in result["messages"]:
                if getattr(message, "tool_calls", None):
                    for tool_call in message.tool_calls:
                        tools_used.append(tool_call["name"])

            print("Tools used (in order):", tools_used)
            print("Answer:", result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
# ------4------