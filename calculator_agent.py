import logging
from strands_tools.calculator import calculator
from strands import Agent
from strands.multiagent.a2a import A2AServer

logging.basicConfig(level=logging.INFO)

# Calculator Agent - runs on port 9001
calculator_agent = Agent(
    model="anthropic.claude-3-5-sonnet-20240620-v1:0",
    name="Calculator Agent",
    description="Performs mathematical calculations",
    tools=[calculator]
)

a2a_server = A2AServer(agent=calculator_agent, port=9001)
print("Calculator Agent running on http://127.0.0.1:9001")
a2a_server.serve()
