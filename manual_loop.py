import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import get_today, get_courses, get_assignments

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

tools = [
    {#tool 1:get_today
        "name": "get_today",
        "description": "returns the date of today,use this tool when you want to know what the date is today",
        "parameters": {
            "type": "OBJECT",
            "properties": {},
            "required": [],
        },
    },

    {#tool 2:get_courses
        "name": "get_courses",
        "description": "returns a list of all the courses,use when you need to know what courses you have",
        "parameters": {
            "type": "OBJECT",
            "properties": {},
            "required": [],
        },
    },

    {#tool 3:get_assignments
        "name": "get_assignments",
        "description": "gets course name , and returns a list of assignments and their date",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "course_name": {
                    "type": "STRING",
                    "description": "The exact name of the course.",
                }
            },
            "required": ["course_name"],
        },
    },
]

gemini_tools = [types.Tool(function_declarations=tools)]

#A dict that maps a tool name to an implementation
tool_impls = {
    "get_today": get_today,
    "get_courses": get_courses,
    "get_assignments": get_assignments,
}


def run_with_tools(user_message: str) -> str:
    messages = [types.Content(role="user", parts=[types.Part.from_text(text=user_message)])]
    llm_calls = 0 #count how many times the loop called to the Api's model 
    total_input_tokens = 0
    tools_used = []

    config = types.GenerateContentConfig(
        tools=gemini_tools,
        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
    )

    while True:#infinite loop - because we dont know how much iterations the model will do to answer about user question.
        llm_calls += 1
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=config,
        )

        input_tokens = response.usage_metadata.prompt_token_count #pulls out from the LLM'S answer the number of input tokens that sent to him in this iteration
        total_input_tokens += input_tokens

        print(f"1- function_calls: {response.function_calls} | input_tokens: {input_tokens}")
        print(f"2- response.candidates: {response.candidates[0].content}")

        if not response.function_calls:
            print(
                f"\n[Summary] LLM calls: {llm_calls} | Tools used: {tools_used} | Total input tokens: {total_input_tokens}\n"
            )
            return response.text or ""

        messages.append(response.candidates[0].content)

        tool_results = [] #to collect all the results of the tools that run in this round
        for call in response.function_calls: #extracting the details from the model's request
            tool_name = call.name
            tool_input = dict(call.args) if call.args else {}
            tools_used.append(tool_name)

            print(f" -> calling {tool_name}({tool_input})")

            func = tool_impls[tool_name]
            result = func(**tool_input) #unpacking the dict to parameters with a name

            tool_results.append(
                types.Part.from_function_response(
                    name=tool_name,
                    response={"result": result},
                )
            )

        messages.append(types.Content(role="user", parts=tool_results))


if __name__ == "__main__":
    print("=== Request 1 ===")
    print(run_with_tools("אילו קורסים אני לומד?"))

    print("\n=== Request 2 ===")
    print(run_with_tools("כמה מטלות יש לי בסך הכול, בכל הקורסים?"))