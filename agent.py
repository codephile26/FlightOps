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

Use the available tools to answer airline operational questions.

For questions about whether a flight can depart on time:
- Check the flight status.
- Check weather at the departure airport.
- Check the aircraft's maintenance history.
- Combine the findings before answering.

Use information from previous tool results to determine
which additional tools are required.

Do not invent information.
If data is missing, clearly state that it is unavailable.
If a tool returns an error, explain the limitation.
Do not claim a flight will depart on time based only
on its scheduled departure time.
"""

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MAX_STEPS = 6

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

    tool_history = []

    chat = client.chats.create(
        model=MODEL_NAME,
        config=agent_config
    )

    response = chat.send_message(question)

    for step in range(1, MAX_STEPS + 1):

        print(f"\n--- Agent Step {step} ---")

        # Check whether the model has finished
        if not response.function_calls:
            return (
                response.text or "No answer returned.",
                tool_history
            )

        tool_responses = []

        # Process all tool calls requested in this response
        for function_call in response.function_calls:

            tool_name = function_call.name
            arguments = dict(function_call.args or {})

            print(f"Tool requested: {tool_name}")
            print(f"Arguments: {arguments}")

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

            tool_history.append({
                    "tool_name": tool_name,
                    "arguments": arguments,
                    "result": result
            })

            tool_response = types.Part.from_function_response(
                name=tool_name,
                response=result
            )

            tool_responses.append(tool_response)

        # Send all tool results back to Gemini
        response = chat.send_message(
            message=tool_responses
        )

    # Check if the last allowed step produced a final answer
    if not response.function_calls:
        return response.text or "No answer returned.", tool_history

    return (f"Agent stopped after {MAX_STEPS} steps without reaching a final answer."),tool_history