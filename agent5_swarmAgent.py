import logging
from strands import Agent
from strands.multiagent import Swarm

# Enable debug logs
logging.getLogger("strands.multiagent").setLevel(logging.DEBUG)
logging.basicConfig(
    format="%(levelname)s | %(name)s | %(message)s",
    handlers=[logging.StreamHandler()]
)

# Create specialized research agents
researcher = Agent(
    name="researcher",
    model="anthropic.claude-3-5-sonnet-20240620-v1:0",
    system_prompt="You are a deep research specialist. Conduct thorough research on topics, gather comprehensive information, and identify key areas that need further investigation."
)

analyst = Agent(
    name="analyst", 
    model="anthropic.claude-3-5-sonnet-20240620-v1:0",
    system_prompt="You are a data analyst. Analyze research findings, identify patterns, trends, and provide detailed analytical insights."
)

fact_checker = Agent(
    name="fact_checker",
    model="anthropic.claude-3-5-sonnet-20240620-v1:0", 
    system_prompt="You are a fact-checking specialist. Verify information accuracy, cross-reference sources, and ensure research quality."
)

synthesizer = Agent(
    name="synthesizer",
    model="anthropic.claude-3-5-sonnet-20240620-v1:0",
    system_prompt="You are a synthesis expert. Combine all research findings into a comprehensive, well-structured final report."
)

# Create research swarm with adjusted timeouts
research_swarm = Swarm(
    [researcher, analyst, fact_checker, synthesizer],
    entry_point=researcher,
    max_handoffs=8,
    max_iterations=8,
    execution_timeout=300.0,  # 5 minutes
    node_timeout=60.0,        # 1 minute per agent
    repetitive_handoff_detection_window=4,
    repetitive_handoff_min_unique_agents=2
)

# Execute deep research task
print("🔬 Starting Deep Research Swarm...")
print("=" * 60)

research_topic = "Impact of artificial intelligence on future job markets and workforce transformation"

result = research_swarm(f"Conduct comprehensive research on: {research_topic}")

print("\n" + "=" * 60)
print("📊 SWARM EXECUTION RESULTS")
print("=" * 60)
print(f"Status: {result.status}")
print(f"Agents involved: {[node.node_id for node in result.node_history]}")
print(f"Total iterations: {result.execution_count}")
print(f"Execution time: {result.execution_time}ms")

print("\n" + "=" * 60)
print("📋 FINAL RESEARCH REPORT")
print("=" * 60)

if result.status.name == "COMPLETED":
    # Try to get the final result from the last agent
    if result.node_history:
        final_result = result.node_history[-1].result
        print(final_result)
    else:
        print("No results available")
else:
    print(f"Swarm execution failed with status: {result.status}")
    print("This is experimental functionality - timeouts may occur with complex tasks")
