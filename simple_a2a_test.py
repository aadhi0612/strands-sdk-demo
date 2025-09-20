from strands import Agent

# Simple test without A2A - just direct agent communication
calculator_agent = Agent(
    model="anthropic.claude-3-5-sonnet-20240620-v1:0",
    name="Calculator Agent",
    tools=[],
    system_prompt="You are a calculator. Perform mathematical calculations."
)

coordinator_agent = Agent(
    model="anthropic.claude-3-5-sonnet-20240620-v1:0", 
    name="Coordinator Agent",
    system_prompt="You coordinate tasks and summarize results."
)

# Simulate A2A communication
calc_result = calculator_agent("Calculate 15 * 23")
print("Calculator result:", calc_result)

summary = coordinator_agent(f"Summarize this calculation result: {calc_result}")
print("Coordinator summary:", summary)
