#!/bin/bash

echo "Starting Calculator Agent on port 9001..."
python3 calculator_agent.py &
CALC_PID=$!

echo "Starting Coordinator Agent on port 9000..."
python3 coordinator_agent.py &
COORD_PID=$!

echo "Agents started. PIDs: Calculator=$CALC_PID, Coordinator=$COORD_PID"
echo "Press Ctrl+C to stop all agents"

# Wait for interrupt
trap "echo 'Stopping agents...'; kill $CALC_PID $COORD_PID; exit" INT
wait
