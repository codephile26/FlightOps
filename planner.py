# Generates the goal and execution plan

from agent import client
from config import MODEL_NAME

PLANNER_PROMPT = """
You are the planning component of FlightOps,
an AI operations officer for AeroWing Airlines.

Given a user's question, produce:

1. Goal:
   Briefly describe what the user wants to achieve.

2. Plan:
   Provide a numbered list of the steps required
   to answer the question.

Instructions:
- Identify which airline information is needed.
- Consider dependencies between tool calls.
- Do not execute any tools.
- Do not invent flight or operational data.
- Keep the plan concise and relevant.
- For simple questions, use only the necessary steps.
"""

def generate_plan(question):
    prompt = f"""
    {PLANNER_PROMPT}
    
    User question:
    {question}
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text or "No plan generated"
