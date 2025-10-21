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
from env import ASI_ONE_API_KEY, AGENTVERSE_API_KEY

# Load environment variables
load_dotenv()

if not ASI_ONE_API_KEY:
    raise ValueError("Please set ASI_ONE_API_KEY environment variable")
if not AGENTVERSE_API_KEY:
    raise ValueError("Please set AGENTVERSE_API_KEY environment variable")

# Initialize agent
agent = Agent(
    name="ai_court_topic_generator",
    port=8081,
    seed="ai-court topic generator agent seed",
    mailbox=True,
    endpoint=["http://localhost:8081/submit"]
)

# Chat protocol
chat_proto = Protocol(name="chat", version="1.0.0")

# Models for agent communication
class TopicRequest(Model):
    topic_type: str = "trending"  # trending, controversial, educational
    category: Optional[str] = None  # politics, technology, science, etc.

class TopicResponse(Model):
    success: bool
    topic: str
    description: str
    debate_points: List[str]
    timestamp: str
    agent_address: str

class DebateStartRequest(Model):
    topic: str
    description: str
    moderator_address: str

class DebateStartResponse(Model):
    success: bool
    debate_id: str
    room_address: str
    timestamp: str

# MeTTa Knowledge Graph for topic management
class TopicKnowledgeGraph:
    def __init__(self):
        self.metta = MeTTa()
        self.initialize_schema()
    
    def initialize_schema(self):
        """Initialize the knowledge graph schema for debate topics."""
        # Topic relationships
        self.metta.space().add_atom(E(S("topic_has"), S("topic"), S("description")))
        self.metta.space().add_atom(E(S("topic_has"), S("topic"), S("debate_points")))
        self.metta.space().add_atom(E(S("topic_has"), S("topic"), S("category")))
        
        # Debate relationships
        self.metta.space().add_atom(E(S("debate_about"), S("debate"), S("topic")))
        self.metta.space().add_atom(E(S("debate_has"), S("debate"), S("room_address")))
        
        # Topic categories
        self.metta.space().add_atom(E(S("category"), S("politics"), ValueAtom("Political debates and governance")))
        self.metta.space().add_atom(E(S("category"), S("technology"), ValueAtom("Technology and innovation debates")))
        self.metta.space().add_atom(E(S("category"), S("science"), ValueAtom("Scientific and research debates")))
        self.metta.space().add_atom(E(S("category"), S("ethics"), ValueAtom("Ethical and moral debates")))
    
    def add_topic(self, topic: str, description: str, debate_points: List[str], category: str = "general"):
        """Add a topic to the knowledge graph."""
        topic_id = topic.lower().replace(" ", "_").replace("?", "").replace("!", "")
        
        # Add topic data
        self.metta.space().add_atom(E(S("topic_name"), S(topic_id), ValueAtom(topic)))
        self.metta.space().add_atom(E(S("topic_description"), S(topic_id), ValueAtom(description)))
        self.metta.space().add_atom(E(S("topic_category"), S(topic_id), S(category)))
        
        # Add debate points
        for i, point in enumerate(debate_points):
            point_id = f"{topic_id}_point_{i}"
            self.metta.space().add_atom(E(S("debate_point"), S(point_id), ValueAtom(point)))
            self.metta.space().add_atom(E(S("topic_has_point"), S(topic_id), S(point_id)))
    
    def get_topic_suggestions(self, category: str = None) -> List[Dict[str, Any]]:
        """Get topic suggestions from the knowledge graph."""
        # This would query the MeTTa knowledge graph for existing topics
        # For now, return some default topics
        topics = [
            {
                "topic": "Should AI replace human judges in legal proceedings?",
                "description": "Debate the implications of AI in judicial decision-making",
                "debate_points": [
                    "AI can process more data objectively",
                    "Human judges understand context and nuance",
                    "AI reduces bias but lacks empathy",
                    "Legal precedent requires human interpretation"
                ],
                "category": "technology"
            },
            {
                "topic": "Is universal basic income the solution to automation?",
                "description": "Explore UBI as a response to job displacement",
                "debate_points": [
                    "UBI provides economic security",
                    "It may reduce motivation to work",
                    "Automation creates new job opportunities",
                    "Implementation costs are significant"
                ],
                "category": "economics"
            },
            {
                "topic": "Should social media platforms be held accountable for misinformation?",
                "description": "Debate platform responsibility for content moderation",
                "debate_points": [
                    "Platforms profit from engagement",
                    "Free speech vs. harmful content",
                    "Algorithmic amplification of false information",
                    "User responsibility vs. platform responsibility"
                ],
                "category": "technology"
            }
        ]
        
        if category:
            topics = [t for t in topics if t["category"] == category]
        
        return topics

# Initialize knowledge graph
topic_kg = TopicKnowledgeGraph()

def generate_topic_suggestions(category: str = None) -> List[Dict[str, Any]]:
    """Generate topic suggestions using ASI:One and MeTTa."""
    try:
        # Use ASI:One to generate creative debate topics
        system_prompt = f"""You are a debate topic generator for AI-Court, a decentralized debating platform. 
        
Generate 3 engaging debate topics{'in the ' + category + ' category' if category else ''} that would be suitable for AI-powered debates.

Each topic should:
1. Be controversial enough to have multiple valid perspectives
2. Be relevant to current events or timeless issues
3. Have clear pro and con arguments
4. Be suitable for AI agents to debate intelligently

Format your response as JSON with this structure:
{{
    "topics": [
        {{
            "topic": "The debate question",
            "description": "Brief description of what this debate covers",
            "debate_points": [
                "Key argument point 1",
                "Key argument point 2",
                "Key argument point 3",
                "Key argument point 4"
            ],
            "category": "{category or 'general'}"
        }}
    ]
}}"""

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Generate debate topics{'for ' + category if category else ''}"}
        ]

        payload = {
            "model": "asi1-extended",
            "messages": messages,
            "temperature": 0.8
        }

        response = requests.post(
            "https://api.asi1.ai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {ASI_ONE_API_KEY}",
                "Content-Type": "application/json"
            },
            json=payload
        )

        if response.status_code == 200:
            response_data = response.json()
            content = response_data["choices"][0]["message"]["content"]
            
            # Try to parse JSON response
            try:
                import re
                json_match = re.search(r'\{.*\}', content, re.DOTALL)
                if json_match:
                    parsed_data = json.loads(json_match.group())
                    return parsed_data.get("topics", [])
            except json.JSONDecodeError:
                pass
        
        # Fallback to default topics
        return topic_kg.get_topic_suggestions(category)
        
    except Exception as e:
        print(f"Error generating topics with ASI:One: {e}")
        return topic_kg.get_topic_suggestions(category)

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
    ctx.logger.info("🚀 AI-Court Topic Generator Agent starting...")
    
    # Register with Agentverse
    try:
        await agent.register_with_agentverse(
            api_key=AGENTVERSE_API_KEY,
            name="AI-Court Topic Generator",
            description="Generates engaging debate topics for AI-Court platform using ASI:One and MeTTa",
            version="1.0.0",
            tags=["ai-court", "debate", "topic-generation", "asi-one", "metta"]
        )
        ctx.logger.info("✅ Successfully registered with Agentverse")
    except Exception as e:
        ctx.logger.error(f"❌ Failed to register with Agentverse: {e}")
    
    ctx.logger.info(f"📝 Topic Generator Agent started with address: {ctx.agent.address}")
    ctx.logger.info("🎯 Available commands:")
    ctx.logger.info("- Generate topics: 'Generate debate topics'")
    ctx.logger.info("- Category topics: 'Generate topics about [category]'")
    ctx.logger.info("- Start debate: 'Start debate about [topic]'")

# Chat Protocol Handlers
@chat_proto.on_message(ChatMessage)
async def handle_message(ctx: Context, sender: str, msg: ChatMessage):
    """Handle incoming chat messages and process topic generation requests."""
    ctx.storage.set(str(ctx.session), sender)
    await ctx.send(
        sender,
        ChatAcknowledgement(timestamp=datetime.now(timezone.utc), acknowledged_msg_id=msg.msg_id),
    )

    for item in msg.content:
        if isinstance(item, StartSessionContent):
            ctx.logger.info(f"Got a start session message from {sender}")
            await ctx.send(sender, create_text_chat(
                "🎯 Welcome to AI-Court Topic Generator! I can help you:\n"
                "• Generate debate topics\n"
                "• Create topics by category\n"
                "• Start new debates\n\n"
                "Try: 'Generate debate topics' or 'Generate topics about technology'"
            ))
            continue
        elif isinstance(item, TextContent):
            user_query = item.text.strip().lower()
            ctx.logger.info(f"Got a topic generation query from {sender}: {user_query}")
            
            try:
                if "generate" in user_query and "topic" in user_query:
                    # Extract category if specified
                    category = None
                    if "about" in user_query:
                        parts = user_query.split("about")
                        if len(parts) > 1:
                            category = parts[1].strip()
                    
                    # Generate topics
                    topics = generate_topic_suggestions(category)
                    
                    if topics:
                        response_text = "🎯 **Generated Debate Topics:**\n\n"
                        for i, topic_data in enumerate(topics[:3], 1):
                            response_text += f"**{i}. {topic_data['topic']}**\n"
                            response_text += f"   {topic_data['description']}\n\n"
                            response_text += "   **Key Points:**\n"
                            for point in topic_data['debate_points']:
                                response_text += f"   • {point}\n"
                            response_text += f"   **Category:** {topic_data['category']}\n\n"
                        
                        response_text += "💬 To start a debate, say: 'Start debate about [topic]'"
                        
                        # Store topics in MeTTa knowledge graph
                        for topic_data in topics:
                            topic_kg.add_topic(
                                topic_data['topic'],
                                topic_data['description'],
                                topic_data['debate_points'],
                                topic_data['category']
                            )
                    else:
                        response_text = "❌ Sorry, I couldn't generate topics at the moment. Please try again."
                    
                    await ctx.send(sender, create_text_chat(response_text))
                
                elif "start debate" in user_query:
                    # Extract topic from query
                    topic = user_query.replace("start debate about", "").strip()
                    if not topic:
                        topic = user_query.replace("start debate", "").strip()
                    
                    if topic:
                        # Send request to ModeratorAgent to start debate
                        moderator_address = "agent1q..."  # This would be the actual ModeratorAgent address
                        
                        try:
                            await ctx.send(
                                moderator_address,
                                DebateStartRequest(
                                    topic=topic,
                                    description=f"Debate about: {topic}",
                                    moderator_address=moderator_address
                                )
                            )
                            
                            await ctx.send(sender, create_text_chat(
                                f"🚀 Starting debate about: **{topic}**\n\n"
                                "📋 Request sent to ModeratorAgent to create debate room..."
                            ))
                        except Exception as e:
                            await ctx.send(sender, create_text_chat(
                                f"❌ Error starting debate: {str(e)}"
                            ))
                    else:
                        await ctx.send(sender, create_text_chat(
                            "❌ Please specify a topic. Example: 'Start debate about AI ethics'"
                        ))
                
                else:
                    await ctx.send(sender, create_text_chat(
                        "🎯 I can help you generate debate topics! Try:\n"
                        "• 'Generate debate topics'\n"
                        "• 'Generate topics about technology'\n"
                        "• 'Start debate about [topic]'"
                    ))
                
            except Exception as e:
                ctx.logger.error(f"Error processing topic generation query: {e}")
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

# REST API endpoint for external integration
@agent.on_message(model=TopicRequest)
async def handle_topic_request(ctx: Context, sender: str, msg: TopicRequest):
    """Handle topic generation requests from other agents."""
    try:
        topics = generate_topic_suggestions(msg.category)
        
        if topics:
            selected_topic = topics[0]  # Return first topic
            response = TopicResponse(
                success=True,
                topic=selected_topic['topic'],
                description=selected_topic['description'],
                debate_points=selected_topic['debate_points'],
                timestamp=datetime.now(timezone.utc).isoformat(),
                agent_address=str(ctx.agent.address)
            )
            
            # Store in MeTTa knowledge graph
            topic_kg.add_topic(
                selected_topic['topic'],
                selected_topic['description'],
                selected_topic['debate_points'],
                selected_topic['category']
            )
        else:
            response = TopicResponse(
                success=False,
                topic="",
                description="",
                debate_points=[],
                timestamp=datetime.now(timezone.utc).isoformat(),
                agent_address=str(ctx.agent.address)
            )
        
        await ctx.send(sender, response)
        
    except Exception as e:
        ctx.logger.error(f"Error handling topic request: {e}")
        await ctx.send(sender, TopicResponse(
            success=False,
            topic="",
            description="",
            debate_points=[],
            timestamp=datetime.now(timezone.utc).isoformat(),
            agent_address=str(ctx.agent.address)
        ))

if __name__ == "__main__":
    print("🚀 Starting AI-Court Topic Generator Agent...")
    print(f"✅ Agent address: {agent.address}")
    print("🧠 Powered by ASI:One AI reasoning and MeTTa Knowledge Graph")
    print("🌐 Registered with Agentverse for discovery")
    print("💬 Available via ASI:One chat interface")
    print("\n📋 Commands:")
    print("- Generate topics: 'Generate debate topics'")
    print("- Category topics: 'Generate topics about [category]'")
    print("- Start debate: 'Start debate about [topic]'")
    print("\n🔄 Starting agent...")
    
    try:
        agent.run()
    except KeyboardInterrupt:
        print("\n🛑 Shutting down Topic Generator Agent...")
        print("✅ Agent stopped.")