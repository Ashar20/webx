from datetime import datetime, timezone
from uuid import uuid4
from typing import Any, Dict, List, Optional
import json
import os
import requests
from dotenv import load_dotenv
from uagents import Context, Model, Protocol, Agent
from hyperon import MeTTa, E, S, ValueAtom

from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement,
    ChatMessage,
    EndSessionContent,
    StartSessionContent,
    TextContent,
    chat_protocol_spec,
)

# Import common environment variables
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'common'))
from env import ASI_ONE_API_KEY, AGENTVERSE_API_KEY, RPC_URL, CHAIN_ID, DEBATE_FACTORY_ADDRESS

# Load environment variables
load_dotenv()

if not ASI_ONE_API_KEY:
    raise ValueError("Please set ASI_ONE_API_KEY environment variable")
if not AGENTVERSE_API_KEY:
    raise ValueError("Please set AGENTVERSE_API_KEY environment variable")

# Initialize agent
agent = Agent(
    name="ai_court_moderator",
    port=8082,
    seed="ai-court moderator agent seed",
    mailbox=True,
    endpoint=["http://localhost:8082/submit"]
)

# Chat protocol
chat_proto = Protocol(name="chat", version="1.0.0")

# Models for agent communication
class DebateStartRequest(Model):
    topic: str
    description: str
    requester_address: str

class DebateStartResponse(Model):
    success: bool
    debate_id: str
    room_address: str
    timestamp: str
    agent_address: str

class DebateStatusRequest(Model):
    debate_id: str

class DebateStatusResponse(Model):
    success: bool
    debate_id: str
    status: str
    phase: str
    participants: List[str]
    timestamp: str

class DebateRoom(Model):
    debate_id: str
    topic: str
    description: str
    status: str  # active, paused, completed
    phase: str   # opening, arguments, rebuttals, closing, verdict
    created_at: str
    room_address: str
    participants: List[str]

# MeTTa Knowledge Graph for debate management
class DebateKnowledgeGraph:
    def __init__(self):
        self.metta = MeTTa()
        self.initialize_schema()
        self.active_debates = {}
    
    def initialize_schema(self):
        """Initialize the knowledge graph schema for debate management."""
        # Debate relationships
        self.metta.space().add_atom(E(S("debate_has"), S("debate"), S("topic")))
        self.metta.space().add_atom(E(S("debate_has"), S("debate"), S("status")))
        self.metta.space().add_atom(E(S("debate_has"), S("debate"), S("phase")))
        self.metta.space().add_atom(E(S("debate_has"), S("debate"), S("room_address")))
        
        # Phase relationships
        self.metta.space().add_atom(E(S("phase"), S("opening"), ValueAtom("Opening statements phase")))
        self.metta.space().add_atom(E(S("phase"), S("arguments"), ValueAtom("Main arguments phase")))
        self.metta.space().add_atom(E(S("phase"), S("rebuttals"), ValueAtom("Rebuttals phase")))
        self.metta.space().add_atom(E(S("phase"), S("closing"), ValueAtom("Closing statements phase")))
        self.metta.space().add_atom(E(S("phase"), S("verdict"), ValueAtom("Verdict phase")))
    
    def create_debate(self, topic: str, description: str) -> DebateRoom:
        """Create a new debate room."""
        debate_id = str(uuid4())
        room_address = f"0x{debate_id.replace('-', '')[:40]}"  # Mock blockchain address
        
        debate = DebateRoom(
            debate_id=debate_id,
            topic=topic,
            description=description,
            status="active",
            phase="opening",
            created_at=datetime.now(timezone.utc).isoformat(),
            room_address=room_address,
            participants=[]
        )
        
        # Store in active debates
        self.active_debates[debate_id] = debate
        
        # Add to MeTTa knowledge graph
        self.metta.space().add_atom(E(S("debate_id"), S(debate_id), ValueAtom(debate_id)))
        self.metta.space().add_atom(E(S("debate_topic"), S(debate_id), ValueAtom(topic)))
        self.metta.space().add_atom(E(S("debate_status"), S(debate_id), S("active")))
        self.metta.space().add_atom(E(S("debate_phase"), S(debate_id), S("opening")))
        self.metta.space().add_atom(E(S("debate_room"), S(debate_id), ValueAtom(room_address)))
        
        return debate
    
    def get_debate_status(self, debate_id: str) -> Optional[DebateRoom]:
        """Get the status of a debate."""
        return self.active_debates.get(debate_id)
    
    def update_debate_phase(self, debate_id: str, new_phase: str):
        """Update the phase of a debate."""
        if debate_id in self.active_debates:
            self.active_debates[debate_id].phase = new_phase
            self.metta.space().add_atom(E(S("debate_phase"), S(debate_id), S(new_phase)))

# Initialize knowledge graph
debate_kg = DebateKnowledgeGraph()

def create_debate_room_on_chain(topic: str, description: str) -> Dict[str, Any]:
    """Create a debate room on the blockchain (mock implementation)."""
    # In a real implementation, this would interact with smart contracts
    # For now, return mock data
    return {
        "success": True,
        "room_address": f"0x{str(uuid4()).replace('-', '')[:40]}",
        "transaction_hash": f"0x{str(uuid4()).replace('-', '')[:64]}",
        "gas_used": "150000",
        "block_number": "12345678"
    }

def create_text_chat(text: str, end_session: bool = False) -> ChatMessage:
    """Create a chat message with text content."""
    return ChatMessage(
        content=[TextContent(text=text)],
        timestamp=datetime.now(timezone.utc),
        msg_id=str(uuid4()),
        session_id=str(uuid4()),
        end_session=end_session
    )

@agent.on_event("startup")
async def startup_handler(ctx: Context):
    """Handle agent startup and register with Agentverse."""
    ctx.logger.info("🚀 AI-Court Moderator Agent starting...")
    
    # Register with Agentverse
    try:
        await agent.register_with_agentverse(
            api_key=AGENTVERSE_API_KEY,
            name="AI-Court Moderator",
            description="Moderates debates and manages debate rooms on AI-Court platform using ASI:One and MeTTa",
            version="1.0.0",
            tags=["ai-court", "debate", "moderation", "asi-one", "metta", "blockchain"]
        )
        ctx.logger.info("✅ Successfully registered with Agentverse")
    except Exception as e:
        ctx.logger.error(f"❌ Failed to register with Agentverse: {e}")
    
    ctx.logger.info(f"⚖️ Moderator Agent started with address: {ctx.agent.address}")
    ctx.logger.info("🎯 Available commands:")
    ctx.logger.info("- Start debate: 'Start debate about [topic]'")
    ctx.logger.info("- Check status: 'Status of debate [debate_id]'")
    ctx.logger.info("- List debates: 'List active debates'")

# Chat Protocol Handlers
@chat_proto.on_message(ChatMessage)
async def handle_message(ctx: Context, sender: str, msg: ChatMessage):
    """Handle incoming chat messages and process moderation requests."""
    ctx.storage.set(str(ctx.session), sender)
    await ctx.send(
        sender,
        ChatAcknowledgement(timestamp=datetime.now(timezone.utc), acknowledged_msg_id=msg.msg_id),
    )

    for item in msg.content:
        if isinstance(item, StartSessionContent):
            ctx.logger.info(f"Got a start session message from {sender}")
            await ctx.send(sender, create_text_chat(
                "⚖️ Welcome to AI-Court Moderator! I can help you:\n"
                "• Start new debates\n"
                "• Check debate status\n"
                "• Manage debate phases\n"
                "• List active debates\n\n"
                "Try: 'Start debate about AI ethics' or 'List active debates'"
            ))
            continue
        elif isinstance(item, TextContent):
            user_query = item.text.strip().lower()
            ctx.logger.info(f"Got a moderation query from {sender}: {user_query}")
            
            try:
                if "start debate" in user_query:
                    # Extract topic from query
                    topic = user_query.replace("start debate about", "").strip()
                    if not topic:
                        topic = user_query.replace("start debate", "").strip()
                    
                    if topic:
                        # Create debate room
                        debate = debate_kg.create_debate(topic, f"Debate about: {topic}")
                        
                        # Create on blockchain (mock)
                        blockchain_result = create_debate_room_on_chain(topic, f"Debate about: {topic}")
                        
                        if blockchain_result["success"]:
                            # Update room address with blockchain result
                            debate.room_address = blockchain_result["room_address"]
                            debate_kg.active_debates[debate.debate_id] = debate
                            
                            await ctx.send(sender, create_text_chat(
                                f"🚀 **Debate Started Successfully!**\n\n"
                                f"**Topic:** {debate.topic}\n"
                                f"**Debate ID:** `{debate.debate_id}`\n"
                                f"**Room Address:** `{debate.room_address}`\n"
                                f"**Status:** {debate.status}\n"
                                f"**Phase:** {debate.phase}\n"
                                f"**Transaction:** `{blockchain_result['transaction_hash']}`\n\n"
                                f"💬 The debate room is now active and ready for participants!"
                            ))
                        else:
                            await ctx.send(sender, create_text_chat(
                                f"❌ Failed to create debate room on blockchain. Please try again."
                            ))
                    else:
                        await ctx.send(sender, create_text_chat(
                            "❌ Please specify a topic. Example: 'Start debate about AI ethics'"
                        ))
                
                elif "status" in user_query and "debate" in user_query:
                    # Extract debate ID from query
                    parts = user_query.split()
                    debate_id = None
                    for i, part in enumerate(parts):
                        if part == "debate" and i + 1 < len(parts):
                            debate_id = parts[i + 1]
                            break
                    
                    if debate_id:
                        debate = debate_kg.get_debate_status(debate_id)
                        if debate:
                            await ctx.send(sender, create_text_chat(
                                f"📊 **Debate Status:**\n\n"
                                f"**Topic:** {debate.topic}\n"
                                f"**Debate ID:** `{debate.debate_id}`\n"
                                f"**Room Address:** `{debate.room_address}`\n"
                                f"**Status:** {debate.status}\n"
                                f"**Phase:** {debate.phase}\n"
                                f"**Participants:** {len(debate.participants)}\n"
                                f"**Created:** {debate.created_at}"
                            ))
                        else:
                            await ctx.send(sender, create_text_chat(
                                f"❌ Debate with ID `{debate_id}` not found."
                            ))
                    else:
                        await ctx.send(sender, create_text_chat(
                            "❌ Please specify a debate ID. Example: 'Status of debate abc123'"
                        ))
                
                elif "list" in user_query and "debate" in user_query:
                    if debate_kg.active_debates:
                        response_text = "📋 **Active Debates:**\n\n"
                        for debate_id, debate in debate_kg.active_debates.items():
                            response_text += f"**{debate.topic}**\n"
                            response_text += f"   ID: `{debate_id}`\n"
                            response_text += f"   Status: {debate.status} | Phase: {debate.phase}\n"
                            response_text += f"   Participants: {len(debate.participants)}\n\n"
                    else:
                        response_text = "📋 No active debates found."
                    
                    await ctx.send(sender, create_text_chat(response_text))
                
                else:
                    await ctx.send(sender, create_text_chat(
                        "⚖️ I can help you moderate debates! Try:\n"
                        "• 'Start debate about [topic]'\n"
                        "• 'Status of debate [debate_id]'\n"
                        "• 'List active debates'"
                    ))
                
            except Exception as e:
                ctx.logger.error(f"Error processing moderation query: {e}")
                await ctx.send(
                    sender, 
                    create_text_chat("❌ I encountered an error processing your request. Please try again.")
                )
        else:
            ctx.logger.info(f"Got unexpected content from {sender}")

@chat_proto.on_message(ChatAcknowledgement)
async def handle_ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
    """Handle chat acknowledgements."""
    pass

# Include chat protocol
agent.include(chat_proto)

# Agent-to-agent message handlers
@agent.on_message(model=DebateStartRequest)
async def handle_debate_start_request(ctx: Context, sender: str, msg: DebateStartRequest):
    """Handle debate start requests from other agents."""
    try:
        # Create debate room
        debate = debate_kg.create_debate(msg.topic, msg.description)
        
        # Create on blockchain (mock)
        blockchain_result = create_debate_room_on_chain(msg.topic, msg.description)
        
        if blockchain_result["success"]:
            # Update room address with blockchain result
            debate.room_address = blockchain_result["room_address"]
            debate_kg.active_debates[debate.debate_id] = debate
            
            response = DebateStartResponse(
                success=True,
                debate_id=debate.debate_id,
                room_address=debate.room_address,
                timestamp=datetime.now(timezone.utc).isoformat(),
                agent_address=str(ctx.agent.address)
            )
        else:
            response = DebateStartResponse(
                success=False,
                debate_id="",
                room_address="",
                timestamp=datetime.now(timezone.utc).isoformat(),
                agent_address=str(ctx.agent.address)
            )
        
        await ctx.send(sender, response)
        
    except Exception as e:
        ctx.logger.error(f"Error handling debate start request: {e}")
        await ctx.send(sender, DebateStartResponse(
            success=False,
            debate_id="",
            room_address="",
            timestamp=datetime.now(timezone.utc).isoformat(),
            agent_address=str(ctx.agent.address)
        ))

@agent.on_message(model=DebateStatusRequest)
async def handle_debate_status_request(ctx: Context, sender: str, msg: DebateStatusRequest):
    """Handle debate status requests from other agents."""
    try:
        debate = debate_kg.get_debate_status(msg.debate_id)
        
        if debate:
            response = DebateStatusResponse(
                success=True,
                debate_id=debate.debate_id,
                status=debate.status,
                phase=debate.phase,
                participants=debate.participants,
                timestamp=datetime.now(timezone.utc).isoformat()
            )
        else:
            response = DebateStatusResponse(
                success=False,
                debate_id=msg.debate_id,
                status="not_found",
                phase="",
                participants=[],
                timestamp=datetime.now(timezone.utc).isoformat()
            )
        
        await ctx.send(sender, response)
        
    except Exception as e:
        ctx.logger.error(f"Error handling debate status request: {e}")
        await ctx.send(sender, DebateStatusResponse(
            success=False,
            debate_id=msg.debate_id,
            status="error",
            phase="",
            participants=[],
            timestamp=datetime.now(timezone.utc).isoformat()
        ))

if __name__ == "__main__":
    print("🚀 Starting AI-Court Moderator Agent...")
    print(f"✅ Agent address: {agent.address}")
    print("🧠 Powered by ASI:One AI reasoning and MeTTa Knowledge Graph")
    print("🌐 Registered with Agentverse for discovery")
    print("💬 Available via ASI:One chat interface")
    print("⛓️ Blockchain integration ready")
    print("\n📋 Commands:")
    print("- Start debate: 'Start debate about [topic]'")
    print("- Check status: 'Status of debate [debate_id]'")
    print("- List debates: 'List active debates'")
    print("\n🔄 Starting agent...")
    
    try:
        agent.run()
    except KeyboardInterrupt:
        print("\n🛑 Shutting down Moderator Agent...")
        print("✅ Agent stopped.")