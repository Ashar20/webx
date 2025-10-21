"""
MeTTa Store for AI-Court Knowledge Persistence
Handles reasoning and knowledge graph outputs for Judge scoring
"""
import json
import os
from typing import Dict, List, Any, Optional
from datetime import datetime

class MeTTaStore:
    def __init__(self, store_path: str = "agents/common/metta_store.json"):
        self.store_path = store_path
        self.data = self._load_store()
    
    def _load_store(self) -> Dict[str, Any]:
        """Load existing MeTTa store or create new one"""
        if os.path.exists(self.store_path):
            try:
                with open(self.store_path, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                pass
        
        return {
            "debates": {},
            "verdicts": {},
            "knowledge_graph": {},
            "reasoning_logs": [],
            "created_at": datetime.now().isoformat(),
            "last_updated": datetime.now().isoformat()
        }
    
    def _save_store(self):
        """Save MeTTa store to disk"""
        self.data["last_updated"] = datetime.now().isoformat()
        os.makedirs(os.path.dirname(self.store_path), exist_ok=True)
        with open(self.store_path, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def store_debate_context(self, debate_id: str, context: Dict[str, Any]):
        """Store debate context and arguments"""
        self.data["debates"][debate_id] = {
            "context": context,
            "timestamp": datetime.now().isoformat()
        }
        self._save_store()
    
    def store_verdict(self, debate_id: str, verdict: Dict[str, Any]):
        """Store AI-generated verdict"""
        self.data["verdicts"][debate_id] = {
            "verdict": verdict,
            "timestamp": datetime.now().isoformat()
        }
        self._save_store()
    
    def add_reasoning_log(self, agent: str, reasoning: str, context: Dict[str, Any]):
        """Add reasoning log entry"""
        log_entry = {
            "agent": agent,
            "reasoning": reasoning,
            "context": context,
            "timestamp": datetime.now().isoformat()
        }
        self.data["reasoning_logs"].append(log_entry)
        self._save_store()
    
    def update_knowledge_graph(self, node_id: str, node_data: Dict[str, Any]):
        """Update knowledge graph node"""
        self.data["knowledge_graph"][node_id] = {
            "data": node_data,
            "last_updated": datetime.now().isoformat()
        }
        self._save_store()
    
    def get_debate_context(self, debate_id: str) -> Optional[Dict[str, Any]]:
        """Get stored debate context"""
        return self.data["debates"].get(debate_id)
    
    def get_verdict(self, debate_id: str) -> Optional[Dict[str, Any]]:
        """Get stored verdict"""
        return self.data["verdicts"].get(debate_id)
    
    def get_reasoning_logs(self, agent: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get reasoning logs, optionally filtered by agent"""
        logs = self.data["reasoning_logs"]
        if agent:
            return [log for log in logs if log["agent"] == agent]
        return logs
    
    def get_knowledge_graph(self) -> Dict[str, Any]:
        """Get entire knowledge graph"""
        return self.data["knowledge_graph"]

# Global MeTTa store instance
metta_store = MeTTaStore()
