# AI-Court: Decentralized Debating Platform

A unified platform combining AI agents from BrandX and blockchain UI from blockchAIn to create a decentralized debating system powered by ASI agents and Web3 technology.

## 🏗️ Architecture

### Frontend (UI)
- **Source**: blockchAIn/web
- **Tech**: Next.js with Web3 integration
- **Features**: Real-time debate viewing, betting interface, jury panels

### Agents (AI/ASI)
- **Source**: BrandX/Agents → ai-court/agents
- **Tech**: uAgents with ASI:One integration
- **Agents**:
  - `TopicGeneratorAgent`: Fetches trending topics
  - `ModeratorAgent`: Creates debate rooms on-chain
  - `ClerkAgent`: Handles IPFS statements and commits
  - `JudgeAgent`: AI reasoning via MeTTa for scoring
  - `BailiffAgent`: Monitors blockchain logs and compliance

### Smart Contracts
- **Source**: blockchAIn (extended)
- **Tech**: Solidity contracts for debate rooms, betting, jury management

## 🚀 Quick Start

### 1. Environment Setup
```bash
cp .env.example .env
# Edit .env with your API keys and blockchain configuration
```

### 2. Install Dependencies
```bash
# Frontend dependencies
cd web && pnpm install && cd ..

# Python dependencies
pip install uagents metta requests python-dotenv
```

### 3. Run Agents
```bash
./scripts/run_agents.sh
```

### 4. Start Frontend
```bash
cd web && pnpm dev
```

## 🔧 Configuration

### Required Environment Variables
- `ASI_ONE_API_KEY`: ASI:One API key for agent communication
- `AGENTVERSE_API_KEY`: Agentverse registration key
- `RPC_URL`: Blockchain RPC endpoint
- `CHAIN_ID`: Target blockchain chain ID
- `DEBATE_FACTORY_ADDRESS`: Smart contract address
- Agent private keys for blockchain interactions

## 📊 Data Flow

1. **Topic Generation**: TopicGeneratorAgent fetches trending topics
2. **Debate Creation**: ModeratorAgent creates on-chain debate room
3. **Statement Handling**: ClerkAgent manages IPFS statements and commits
4. **AI Judging**: JudgeAgent uses MeTTa reasoning for scoring
5. **Monitoring**: BailiffAgent ensures compliance and quorum
6. **UI Display**: Frontend shows real-time blockchain data

## 🧠 Knowledge Layer

- **MeTTa Store**: Persistent knowledge graph and reasoning logs
- **IPFS Integration**: Decentralized statement storage
- **Blockchain Events**: Real-time contract event monitoring

## 🔗 Integration Points

- **ASI:One Chat**: Agent communication and command interface
- **Blockchain**: Smart contract interactions for debate management
- **IPFS**: Decentralized storage for debate content
- **Envio**: GraphQL API for blockchain data queries

## 📁 Project Structure

```
ai-court/
├── web/                    # Next.js frontend (from blockchAIn)
├── agents/
│   ├── court/             # AI-Court specific agents
│   │   ├── TopicGeneratorAgent/
│   │   ├── ModeratorAgent/
│   │   ├── ClerkAgent/
│   │   ├── JudgeAgent/
│   │   └── BailiffAgent/
│   ├── common/            # Shared utilities
│   │   ├── env.py         # Environment configuration
│   │   └── metta_store.py # Knowledge persistence
│   └── experimental/      # Additional BrandX agents
├── contracts/             # Smart contracts (future)
├── scripts/               # Run scripts
│   └── run_agents.sh      # Agent startup script
└── .env.example          # Environment template
```

## 🎯 Success Criteria

- ✅ BrandX ASI agents fully functional
- ✅ blockchAIn UI integrated and functional  
- ✅ Unified environment configuration
- ✅ Parallel agent execution
- ✅ Real blockchain data integration
- ✅ No mock data - all live systems

## 🔄 Development Workflow

1. **Agent Development**: Modify agents in `agents/court/`
2. **UI Development**: Update frontend in `web/`
3. **Testing**: Use `./scripts/run_agents.sh` for agent testing
4. **Integration**: Verify ASI:One chat and blockchain connectivity

## 📝 Notes

- All agents register with Agentverse for ASI:One integration
- MeTTa reasoning provides transparent AI decision-making
- Blockchain events drive real-time UI updates
- IPFS ensures decentralized content storage
