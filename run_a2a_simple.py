from strands import Agent

print("=== Multi-Agent A2A Demo ===\n")

# Agent 1: Calculator Agent
print("🔢 AGENT 1: Calculator Agent")
print("Role: Performs mathematical calculations")
calculator_agent = Agent(
    model="anthropic.claude-3-5-sonnet-20240620-v1:0",
    system_prompt="You are a calculator agent. Perform calculations and return precise numerical results."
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
calc_result = calculator_agent("Calculate: 10000 * (1.05)^3 for compound interest")
print(f"✅ Calculator Result: {calc_result}")

# Step 2: Coordinator Agent summarizes
print("\n📋 Coordinator Agent summarizing...")
final_summary = coordinator_agent(f"Create a business summary of this calculation: {calc_result}")
print(f"✅ Final Summary: {final_summary}")

print("\n" + "="*50)
print("✅ DEMO COMPLETE: Two agents collaborated successfully!")
print("="*50)
