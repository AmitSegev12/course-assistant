import json
from dotenv import load_dotenv
from anthropic import Anthropic

from tools import get_today, get_courses, get_assignments

load_dotenv()
client = Anthropic()

tools = [
    {
        "name": "get_today",
        "description": "Use this tool when you need to know today's date.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
    {
        "name": "get_courses",
        "description": "Use this tool when the user asks which courses exist or wants a list of all courses.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
    {
        "name": "get_assignments",
        "description": "Use this tool when you need the assignments and due dates for a specific course.",
        "input_schema": {
            "type": "object",
            "properties": {
                "course_name": {
                    "type": "string",
                    "description": "The exact name of the course.",
                }
            },
            "required": ["course_name"],
        },
    },
]

tool_impls = {
    "get_today": get_today,
    "get_courses": get_courses,
    "get_assignments": get_assignments,
}


def run_with_tools(user_message: str) -> str:
    messages = [{"role": "user", "content": user_message}]
    llm_calls = 0
    total_input_tokens = 0
    tools_used = []

    while True:
        llm_calls += 1
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            tools=tools,
            messages=messages,
        )

        input_tokens = response.usage.input_tokens
        total_input_tokens += input_tokens

        print(f"1- stop reason: {response.stop_reason} | input_tokens: {input_tokens}")
        print(f"2- response.content: {response.content}")

        if response.stop_reason == "end_turn":
            print(
                f"\n[Summary] LLM calls: {llm_calls} | Tools used: {tools_used} | Total input tokens: {total_input_tokens}\n"
            )
            for block in response.content:
                if block.type == "text":
                    return block.text
            return ""

        messages.append({"role": "assistant", "content": response.content})

        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                tool_name = block.name
                tool_input = block.input
                tools_used.append(tool_name)

                print(f" -> calling {tool_name}({tool_input})")

                func = tool_impls[tool_name]
                result = func(**tool_input)

                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(result, ensure_ascii=False),
                    }
                )

        messages.append({"role": "user", "content": tool_results})


if __name__ == "__main__":
    print("=== Request 1 ===")
    print(run_with_tools("אילו קורסים אני לומד?"))

    print("\n=== Request 2 ===")
    print(run_with_tools("כמה מטלות יש לי בסך הכול, בכל הקורסים?"))