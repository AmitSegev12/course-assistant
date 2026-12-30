from langchain.agents import create_agent
from tools import get_today, get_courses , get_assignments ,get_upcoming_deadlines,add_course,add_assignment,add_note
from dotenv import load_dotenv


load_dotenv()


#-------------------4.1--------------------------
system_prompt=(
        "You are a course assistant. Use the tools to answer. "
        "Do NOT add a course that already exists. "
        "Do NOT add an assignment to a course that does not exist."
    )
#-------------------4.1--------------------------

#create agent with the model , tools and system prompt
agent=create_agent(
    model = "claude-sonnet-4-6",
    tools = [get_today,get_courses , get_assignments ,get_upcoming_deadlines,add_course,add_assignment,add_note],
    system_prompt = system_prompt
)


#run 6 requests
test_prompts = [
    "What courses am I taking?",
    "Add the course Ethics, lecturer Dr. David Statter, 2 credits",
    "For the course Ethics, add an assignment 'Homework 1' due on 15.1, weight 10",
    "Add the course Ethics again",
    "For the course Operating Systems, add an assignment 'Exercise 1' due on 20.1, weight 5",
    "What is due in the upcoming month?",
    #"מה המטלות בקורס AI-Driven Programming?"
    #"ומתי צריך להגיש את הראשונה?"
]

for prompt_text in test_prompts:
    print(f"\nUser:{prompt_text}")
    result = agent.invoke(
        {"messages":[{"role":"user",
        "content":prompt_text}]})

    tools_used = [] #initializing new empty list to each request
    for message in result["messages"]:
        if getattr(message, "tool_calls", None):
            for tool_call in message.tool_calls:
                tools_used.append(tool_call["name"])

    print("Tools used (in order):", tools_used) #prints the ordered list of the tools invoked for this prompt
    print("Answer:", result["messages"][-1].content)
