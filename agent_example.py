from strands import Agent

# Create an agent with Claude 3.5 Sonnet
agent = Agent(model="anthropic.claude-3-5-sonnet-20240620-v1:0")

# Ask the agent a question
agent("Tell me about agentic AI")
