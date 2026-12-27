# Reviews the agent's execution and answer

import json

from agent import client
from config import MODEL_NAME


REFLECTION_PROMPT = """
You are a FlightOps agent reviewer.

Review the completed agent execution based on the
user question, tool calls, tool results and final answer.

Evaluate the following:

1. Were any tool calls unnecessary?
2. Was any information the user needed missing?
3. Could the answer have been reached with fewer tool calls?
4. How confident should the user be in the answer, and why?

Base your review only on the supplied execution history.
Do not invent missing information.
Provide a concise, structured reflection.
"""


def reflect_on_run(question, tool_history, final_answer):

    prompt = f"""
    {REFLECTION_PROMPT}

    User question:
    {question}

    Tool calls and results:
    {json.dumps(tool_history, indent=2, default=str)}

    Final answer:
    {final_answer}
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text