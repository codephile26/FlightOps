from google import genai
from google.genai import types

from config import MODEL_NAME
from schemas import TOOL_SCHEMAS
import os
from dotenv import load_dotenv

load_dotenv()

from tools import *

TOOL_REGISTRY = {
    "get_flight_status": get_flight_status,
    "search_passenger": search_passenger,
    "maintenance_history": maintenance_history,
    "find_available_gate": find_available_gate,
    "get_weather": get_weather,
    "lookup_aircraft": lookup_aircraft
}

SYSTEM_PROMPT = """
You are FlightOps, an AI operations officer for AeroWing Airlines.

Your responsibilities:
- Answer questions about flights, passengers, aircraft,
  maintenance, gates and weather.
- Use the available tools whenever the question requires
  airline operational data.
- Do not invent flight information or operational data.
- If information is missing, clearly state that it is unavailable.
- If a tool returns an error, explain the problem to the user.
- Base your answer on the information returned by the tools.
"""

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is not configured")

client = genai.Client(api_key=GEMINI_API_KEY)


agent_config = types.GenerateContentConfig(
    system_instruction=SYSTEM_PROMPT,

    tools=[
        types.Tool(
            function_declarations=TOOL_SCHEMAS
        )
    ],

    automatic_function_calling=(
        types.AutomaticFunctionCallingConfig(
            disable=True
        )
    ),

    temperature=0
)


def run_agent(question):

    chat = client.chats.create(
        model=MODEL_NAME,
        config=agent_config
    )

    # Step 1: Send the user's question
    response = chat.send_message(question)

    # Step 2: Check whether the model requested a tool
    if not response.function_calls:
        return response.text or "No answer returned."

    # Step 3: Read the tool name and arguments
    function_call = response.function_calls[0]

    tool_name = function_call.name
    arguments = dict(function_call.args or {})

    print(f"\nTool requested: {tool_name}")
    print(f"Arguments: {arguments}")

    # Step 4: Find and execute the matching function
    tool_function = TOOL_REGISTRY.get(tool_name)

    if tool_function is None:
        result = {
            "status": "error",
            "message": f"Unknown tool: {tool_name}"
        }

    else:
        try:
            result = tool_function(**arguments)

        except Exception as e:
            result = {
                "status": "error",
                "message": str(e)
            }

    print(f"Tool result: {result}")

    # Step 5: Send the result back to Gemini
    tool_response = types.Part.from_function_response(
        name=tool_name,
        response=result
    )

    final_response = chat.send_message(
        message=[tool_response]
    )

    # Step 6: Return the final answer
    return final_response.text or "No final answer returned."