import json
from dotenv import load_dotenv
from anthropic import Anthropic

from tools import get_today, get_courses, get_assignments

load_dotenv()
client = Anthropic()

tools = [
    {#tool 1:get_today
        "name": "get_today",
        "description": "returns the date of today,use this tool when you want to know what the date is today",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },

    {#tool 2:get_courses
        "name": "get_courses",
        "description": "returns a list of all the courses,use when you need to know what courses you have",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },

    {#tool 3:get_assignments
        "name": "get_assignments",
        "description": "gets course name , and returns a list of assignments and their date",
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


#A dict that maps a tool name to an implementation
tool_impls = {
    "get_today": get_today,
    "get_courses": get_courses,
    "get_assignments": get_assignments,
}


def run_with_tools(user_message: str) -> str:
    messages = [{"role": "user", "content": user_message}]
    llm_calls = 0 #count how many times the loop called to the Api's model 
    total_input_tokens = 0
    tools_used = []


    while True:#infinite loop - because we dont know how much iterations the model will do to answer about user question.
        llm_calls += 1
        response = client.messages.create( 
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            tools=tools,
            messages=messages,
        )

        input_tokens = response.usage.input_tokens #pulls out from the LLM'S answer the number of input tokens that sent to him in this iteration
        total_input_tokens += input_tokens

        print(f"1- stop reason: {response.stop_reason} | input_tokens: {input_tokens}") #prints the stop reason : end_turn or tool_use , and num of input tokens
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

        tool_results = [] #to collect all the results of the tools that run in this round
        for block in response.content:
            if block.type == "tool_use": #extracting the details from the model's request
                tool_name = block.name
                tool_input = block.input
                tools_used.append(tool_name)

                print(f" -> calling {tool_name}({tool_input})")

                func = tool_impls[tool_name]
                result = func(**tool_input) #unpacking the dict to parameters with a name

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