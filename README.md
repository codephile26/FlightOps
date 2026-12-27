# FlightOps – AI Airline Operations Agent

## 1. Project Overview

FlightOps is an AI-powered airline operations assistant that uses tool calling to answer questions related to flight operations. FlightOps can access operational data through Python functions. It can check flight status, search for passengers, retrieve aircraft details, check maintenance history, find available gates and retrieve airport weather information.
The project uses mock airline data stored in Python dictionaries to simulate an internal airline system. The agent uses Google's Gemini model to understand the user's question, create a plan, select the appropriate tools and generate an answer based on the tool results.
The main objective of this project is to understand how tool calling, planning and reflection work in an AI agent without using an existing agent framework.

## 2. Architecture and Approach

### Architecture

The application consists of the following components:
Mock data: Stores flight, aircraft, passenger, maintenance, gate and weather information.
Tools: Python functions that retrieve information from the mock data and return results as dictionaries.
Tool declarations: Describe each tool, its purpose, parameters and required inputs to the Gemini model.
Tool registry: Maps tool names to their corresponding Python functions.
Planner: Identifies the user's goal and generates a plan to answer the question.
Agent: Executes the tool-calling cycle, passes tool results back to Gemini and generates the final answer.
Reflector: Reviews the agent's answer, tool usage, missing information and confidence in the result.

### Tool-calling workflow

The user enters a question.
The planner identifies the goal and creates a plan.
The agent sends the question, system prompt and tool declarations to Gemini.
Gemini requests a tool with the required arguments.
The agent uses the tool registry to find and execute the corresponding Python function.
The tool result is sent back to Gemini.
Gemini either requests another tool or generates the final answer.
The reflector reviews the answer and tool calls.
The agent has a maximum step limit of six to prevent an indefinite tool-calling loop.

### Error handling

The tools return structured dictionaries, including when information is unavailable or a simulated tool failure occurs. This allows the agent to identify missing data and respond appropriately instead of inventing information.
The model requests tool execution, but the Python application controls and performs the actual function calls.

## 3. Project Structure

The following are the various files and their responsibilities in this project:
| File | Responsibility |
| --- | --- |
| `main.py` | Accepts user questions and orchestrates execution |
| `config.py` | Loads environment variables and model configuration |
| `data.py` | Stores mock airline operational data |
| `tools.py` | Implements airline lookup functions |
| `test_tools.py` | Tests tools independently |
| `schemas.py` | Declares tools for the model |
| `agent.py` | Executes the multi-step tool-calling loop |
| `planner.py` | Generates the goal and execution plan |
| `reflector.py` | Reviews the agent's execution and answer |
| `requirements.txt` | Lists Python dependencies |
| `.env.example` | Provides environment variable placeholders |
| `README.md` | Documents the project and final report |

## 4. Model Provider and Model

- Model Provider is Google Gemini.
- Model Used is gemini-3.1-flash-lite.

## 5. Installation and Execution

### Prerequisites

- Python 3.13 (or the version used for development)
- Google Gemini API key
- Internet connection

### Step 1: Clone the Repository

```bash
git clone https://github.com/codephile26/FlightOps.git
cd FlightOps
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

For macOS/Linux:

```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the root directory using `.env.example` as a reference.

```env
GEMINI_API_KEY=your_gemini_api_key
MODEL_NAME=your_gemini_model_name
```

Replace the placeholder values with your actual Gemini API key and model name.

Do not commit the `.env` file to GitHub.

### Step 5: Test the Tools Independently

```bash
python test_tools.py
```

This executes the individual airline tools directly without involving the LLM.

### Step 6: Run FlightOps

```bash
python main.py
```

Enter your operational question when prompted.

Type `exit` to terminate the application.

## 6. Example Questions

### Flight Status

- What is the current status of flight AI203?
- Is flight AI203 delayed?

### Passenger Information

- Find the booking details of [passenger name].
- What is the seat number and destination of [passenger name]?

### Aircraft Maintenance

- What is the maintenance history of [tail number]?
- Does aircraft [tail number] have any open maintenance issues?

### Gate Availability

- Find an available gate in Terminal 2.

### Weather Information

- What are the weather conditions at DEL airport?
- What is the visibility at BLR airport?

### Aircraft Information

- What is the seating capacity of an A320?
- What are the dimensions and fuel capacity of an A320?

### Multi-Tool Execution

- Is flight AI203 likely to depart on time? Consider weather and aircraft maintenance history.

This question requires the agent to retrieve flight status, identify the departure airport and aircraft tail number, check weather, retrieve maintenance history and combine the results.

### Missing Data Handling

- What is the status of flight XX999?
- What is the weather at airport XYZ?

The agent should explain that the requested information is unavailable instead of inventing an answer.

### Tool Failure Handling

- Is [valid BLR departure flight number] likely to depart on time? Consider weather and maintenance history.

The weather tool simulates a service failure for BLR. The agent should acknowledge the unavailable weather information and continue using the remaining available data.

## 7. Part 2: Tool Descriptions and System Prompt Experiment

I tested four configurations to compare the effect of tool descriptions and system prompts on tool selection. The model, tool implementations, parameter schemas and agent loop remained unchanged.

| Experiment | Tool descriptions | System prompt | Observed result |
| --- | --- | --- | --- |
| 1 | Vague | Minimal | Correct tool and gate; planner used an incorrect tool name. |
| 2 | Clear | Minimal | Correct tool and gate. |
| 3 | Vague | Detailed | Correct tool and gate. |
| 4 | Clear | Detailed | Correct tool and gate. |

For the tested flight status question, all four configurations selected `get_flight_status` with the correct argument for flight `AI203` and returned gate `B12` in one tool call. In the vague-description, minimal-prompt configuration, the planner referred to `get_flight_details`, but the agent executed the correct tool.

The results do not establish that either tool descriptions or system prompts had a greater impact on tool selection. More questions and multi-tool scenarios would be needed to compare them more reliably.

## 8. Error Handling

FlightOps handles missing records and tool execution
failures using structured dictionary responses.

The weather tool simulates a service failure for BLR.
Instead of crashing, it returns an error status and
a descriptive message.

The agent passes the tool result back to the model,
allowing it to explain the limitation and continue
using other available information.

The agent also uses MAX_STEPS to prevent an
unbounded tool-calling loop.

## 9. Final Report

### Q1. How does tool grounding differ from document grounding in RAG?

In Assignment 03, grounding depended on retrieving the correct passage from a document. In FlightOps, grounding depends on selecting the correct tool, passing valid arguments and combining the results appropriately. Even if the flight status is retrieved correctly, the agent may give an incomplete answer if it fails to check weather or maintenance history. Tool grounding therefore introduces risks related to tool selection, argument accuracy, execution failures and missing dependencies.

### Q2. What happens if a parameter is renamed in tools.py but not in schemas.py?

The model continues to request the tool using the parameter name defined in the schema. When Python executes the function using keyword arguments, it may raise a TypeError because the function signature no longer matches. The agent's exception handler can return a structured error instead of crashing. Automated tests comparing function signatures with schema parameter names could detect this mismatch before deployment.

### Q3. What changes if FlightOps can cancel bookings or reassign gates?

Currently, FlightOps primarily retrieves information, so an incorrect tool call generally results in an incorrect or incomplete answer. Cancellation and gate reassignment introduce real operational consequences because these actions modify airline records. The agent should require explicit user confirmation before executing such actions. Authorization checks, input validation and audit logging should also be implemented.

### Q4. Which mattered more: tool descriptions or the system prompt?

I conducted a controlled experiment using four configurations: vague tool descriptions with a minimal system prompt, clear tool descriptions with a minimal system prompt, vague tool descriptions with a detailed system prompt, and clear tool descriptions with a detailed system prompt. The model, tool implementations, parameter schemas and agent loop were kept unchanged.
It was observed that all four configurations performed equally well for the question I tested. Each configuration selected get_flight_status with the correct argument and returned gate B12 in a single tool call. Although the planner used an incorrect tool name in the experiment with vague tool descriptions and a minimal system prompt, the agent still executed the correct tool. Based on this experiment, neither the tool description nor the system prompt had a greater impact on tool selection. Clear tool descriptions may help in more complex scenarios, but this experiment did not demonstrate that.