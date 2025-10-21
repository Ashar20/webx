#!/usr/bin/env bash
set -e

# AI-Court Agent Runner Script
# Runs all court agents in parallel

cd "$(dirname "$0")/.."
export PYTHONUNBUFFERED=1

echo "🚀 Starting AI-Court Agents..."
echo "📁 Working directory: $(pwd)"

# Check if Python environment is set up
if ! command -v python &> /dev/null; then
    echo "❌ Python not found. Please install Python 3.8+"
    exit 1
fi

# Check if required packages are installed
echo "🔍 Checking dependencies..."
python -c "import uagents, metta, requests" 2>/dev/null || {
    echo "📦 Installing required packages..."
    pip install uagents metta requests python-dotenv
}

# Load environment variables
if [ -f .env ]; then
    echo "📋 Loading environment variables..."
    export $(cat .env | grep -v '^#' | xargs)
else
    echo "⚠️  No .env file found. Using default values."
fi

# Start agents in parallel
echo "🤖 Starting Court Agents..."

# Topic Generator Agent
echo "📝 Starting TopicGeneratorAgent..."
python agents/court/TopicGeneratorAgent/main.py &
TOPIC_PID=$!

# Moderator Agent  
echo "⚖️  Starting ModeratorAgent..."
python agents/court/ModeratorAgent/main.py &
MODERATOR_PID=$!

# Clerk Agent
echo "📋 Starting ClerkAgent..."
python agents/court/ClerkAgent/agent.py &
CLERK_PID=$!

# Judge Agent
echo "👨‍⚖️ Starting JudgeAgent..."
python agents/court/JudgeAgent/agent.py &
JUDGE_PID=$!

# Bailiff Agent
echo "🚨 Starting BailiffAgent..."
python agents/court/BailiffAgent/agent.py &
BAILIFF_PID=$!

echo ""
echo "✅ All agents started successfully!"
echo "📊 Agent PIDs:"
echo "   TopicGenerator: $TOPIC_PID"
echo "   Moderator: $MODERATOR_PID" 
echo "   Clerk: $CLERK_PID"
echo "   Judge: $JUDGE_PID"
echo "   Bailiff: $BAILIFF_PID"
echo ""
echo "🔗 Check ASI:One chat for agent interactions"
echo "🌐 Frontend available at: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop all agents..."

# Wait for all background processes
wait
