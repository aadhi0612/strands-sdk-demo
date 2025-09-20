import time
from strands import Agent
from strands_tools.calculator import calculator

print("=== Multi-Agent A2A Demo ===\n")

# Agent 1: Calculator Agent (simulated)
print("🔢 AGENT 1: Calculator Agent")
print("Role: Performs mathematical calculations")
calculator_agent = Agent(
    model="anthropic.claude-3-5-sonnet-20240620-v1:0",
    tools=[calculator],
    system_prompt="You are a calculator agent. Perform calculations and return precise results."
)

# Agent 2: Coordinator Agent  
print("\n📋 AGENT 2: Coordinator Agent")
print("Role: Coordinates tasks and provides summaries")
coordinator_agent = Agent(
    model="anthropic.claude-3-5-sonnet-20240620-v1:0",
    system_prompt="You are a coordinator. Summarize results in a clear, business-friendly format."
)

print("\n" + "="*50)
print("DEMO: Calculate compound interest")
print("="*50)

# Step 1: Calculator Agent performs calculation
print("\n🔢 Calculator Agent working...")
calc_request = "Calculate compound interest: Principal=$10000, Rate=5% annually, Time=3 years. Use formula A = P(1 + r)^t"
calc_result = calculator_agent(calc_request)
print(f"Calculator Result: {calc_result}")

# Step 2: Coordinator Agent summarizes
print("\n📋 Coordinator Agent summarizing...")
summary_request = f"Summarize this financial calculation for a business report: {calc_result}"
final_summary = coordinator_agent(summary_request)
print(f"Final Summary: {final_summary}")

print("\n" + "="*50)
print("DEMO COMPLETE: Two agents collaborated successfully!")
print("="*50)
