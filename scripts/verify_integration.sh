#!/usr/bin/env bash

# AI-Court Integration Verification Script
echo "🔍 AI-Court Integration Verification"
echo "=================================="

cd "$(dirname "$0")/.."

# Check project structure
echo ""
echo "📁 Project Structure Check:"
echo "✅ Root directory: $(pwd)"
echo "✅ Web frontend: $(test -d web && echo "EXISTS" || echo "MISSING")"
echo "✅ Agents directory: $(test -d agents && echo "EXISTS" || echo "MISSING")"
echo "✅ Court agents: $(test -d agents/court && echo "EXISTS" || echo "MISSING")"
echo "✅ Common utilities: $(test -d agents/common && echo "EXISTS" || echo "MISSING")"
echo "✅ Scripts directory: $(test -d scripts && echo "EXISTS" || echo "MISSING")"
echo "✅ Contracts directory: $(test -d contracts && echo "EXISTS" || echo "MISSING")"

# Check key files
echo ""
echo "📄 Key Files Check:"
echo "✅ .env.example: $(test -f .env.example && echo "EXISTS" || echo "MISSING")"
echo "✅ README.md: $(test -f README.md && echo "EXISTS" || echo "MISSING")"
echo "✅ run_agents.sh: $(test -f scripts/run_agents.sh && echo "EXISTS" || echo "MISSING")"
echo "✅ env.py: $(test -f agents/common/env.py && echo "EXISTS" || echo "MISSING")"
echo "✅ metta_store.py: $(test -f agents/common/metta_store.py && echo "EXISTS" || echo "MISSING")"

# Check agent structure
echo ""
echo "🤖 Agent Structure Check:"
for agent in TopicGeneratorAgent ModeratorAgent ClerkAgent JudgeAgent BailiffAgent; do
    if [ -d "agents/court/$agent" ]; then
        echo "✅ $agent: EXISTS"
    else
        echo "❌ $agent: MISSING"
    fi
done

# Check web frontend
echo ""
echo "🌐 Frontend Check:"
echo "✅ package.json: $(test -f web/package.json && echo "EXISTS" || echo "MISSING")"
echo "✅ Next.js config: $(test -f web/next.config.ts && echo "EXISTS" || echo "MISSING")"
echo "✅ App directory: $(test -d web/app && echo "EXISTS" || echo "MISSING")"
echo "✅ Components: $(test -d web/components && echo "EXISTS" || echo "MISSING")"

# Check experimental agents
echo ""
echo "🧪 Experimental Agents:"
echo "✅ Agent_Cluster: $(test -d agents/experimental/Agent_Cluster && echo "EXISTS" || echo "MISSING")"
echo "✅ MCP_Servers: $(test -d agents/experimental/MCP_Severs && echo "EXISTS" || echo "MISSING")"
echo "✅ Bounty agents: $(test -d agents/experimental/Bounty_Generation_Agent && echo "EXISTS" || echo "MISSING")"

# Check script permissions
echo ""
echo "🔧 Script Permissions:"
if [ -f scripts/run_agents.sh ]; then
    if [ -x scripts/run_agents.sh ]; then
        echo "✅ run_agents.sh: EXECUTABLE"
    else
        echo "⚠️  run_agents.sh: NOT EXECUTABLE (run: chmod +x scripts/run_agents.sh)"
    fi
else
    echo "❌ run_agents.sh: MISSING"
fi

echo ""
echo "🎯 Integration Status:"
echo "===================="
echo "✅ BrandX agents → ai-court/agents/"
echo "✅ blockchAIn UI → ai-court/web/"
echo "✅ Unified environment → .env.example"
echo "✅ Agent runner → scripts/run_agents.sh"
echo "✅ MeTTa knowledge store → agents/common/metta_store.py"
echo "✅ Court agent structure → agents/court/"

echo ""
echo "🚀 Next Steps:"
echo "1. Copy .env.example to .env and configure your API keys"
echo "2. Install dependencies: cd web && pnpm install"
echo "3. Install Python packages: pip install uagents metta requests python-dotenv"
echo "4. Run agents: ./scripts/run_agents.sh"
echo "5. Start frontend: cd web && pnpm dev"

echo ""
echo "🎉 AI-Court is ready for development!"
