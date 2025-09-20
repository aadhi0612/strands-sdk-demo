import logging
from strands import Agent
from strands.multiagent.a2a import A2AServer
from strands_tools.a2a_client import A2AClientToolProvider

logging.basicConfig(level=logging.INFO)

# Coordinator Agent with A2A client tools - runs on port 9000
provider = A2AClientToolProvider(known_agent_urls=["http://127.0.0.1:9001"])

coordinator_agent = Agent(
    model="anthropic.claude-3-5-sonnet-20240620-v1:0",
    name="Coordinator Agent", 
    description="Coordinates with other agents and summarizes results",
    tools=provider.tools,
    system_prompt="You are a coordinator agent. When asked to perform calculations, use the calculator agent at http://127.0.0.1:9001, then provide a clear summary of the results."
)

a2a_server = A2AServer(agent=coordinator_agent, port=9000)
print("Coordinator Agent running on http://127.0.0.1:9000")
a2a_server.serve()
