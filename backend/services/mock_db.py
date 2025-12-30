"""
Mock Database Module
In-memory storage simulation for the hackathon MVP.
In production, this would be replaced with a proper database (PostgreSQL/MongoDB).
"""

from datetime import datetime
from typing import Dict, List, Optional
from services.data_seeder import get_gates_data, get_temple_profile

# In-memory storage
_db = {
    "gates": {},
    "alerts": [],
    "heatmap_data": [],
    "chatbot_sessions": {},
    "pa_broadcasts": [],
    "stats": {
        "realTimeCrowdDensity": 2500,
        "lastUpdated": datetime.utcnow().isoformat() + "Z"
    }
}

def initialize_db():
    """Initialize the database with seed data from the dataset."""
    # Load gates from data seeder
    gates = get_gates_data()
    for gate in gates:
        _db["gates"][gate["id"]] = {
            **gate,
            "lastUpdated": datetime.utcnow().isoformat() + "Z"
        }
    
    # Initialize with some default heatmap data
    _db["heatmap_data"] = [
        {"x": 10, "y": 20, "intensity": 85, "label": "South Raja Gopuram", "visitorCount": 650},
        {"x": 30, "y": 25, "intensity": 65, "label": "East Gopuram", "visitorCount": 320},
        {"x": 15, "y": 40, "intensity": 55, "label": "West Gopuram", "visitorCount": 280},
        {"x": 25, "y": 15, "intensity": 38, "label": "North Gopuram", "visitorCount": 150},
        {"x": 50, "y": 50, "intensity": 90, "label": "Maha Mandapam", "visitorCount": 850},
        {"x": 60, "y": 30, "intensity": 75, "label": "Darshan Queue", "visitorCount": 450},
    ]

def get_all_gates() -> List[Dict]:
    """Get all gates."""
    return list(_db["gates"].values())

def get_gate_by_id(gate_id: int) -> Optional[Dict]:
    """Get a specific gate by ID."""
    return _db["gates"].get(gate_id)

def update_gate_status(gate_id: int, status: str) -> Optional[Dict]:
    """Update gate status and return updated gate."""
    if gate_id not in _db["gates"]:
        return None
    
    previous_status = _db["gates"][gate_id]["status"]
    _db["gates"][gate_id]["status"] = status
    _db["gates"][gate_id]["lastUpdated"] = datetime.utcnow().isoformat() + "Z"
    
    return {
        "id": gate_id,
        "status": status,
        "previousStatus": previous_status,
        "updatedAt": _db["gates"][gate_id]["lastUpdated"]
    }

def get_alerts() -> List[Dict]:
    """Get all active alerts."""
    return _db["alerts"]

def add_alert(alert: Dict):
    """Add a new alert."""
    _db["alerts"].append(alert)

def get_heatmap_data() -> List[Dict]:
    """Get heatmap data."""
    return _db["heatmap_data"]

def update_crowd_density(density: int):
    """Update real-time crowd density."""
    _db["stats"]["realTimeCrowdDensity"] = density
    _db["stats"]["lastUpdated"] = datetime.utcnow().isoformat() + "Z"

def get_stats() -> Dict:
    """Get dashboard statistics."""
    open_gates = sum(1 for gate in _db["gates"].values() if gate["status"] == "open")
    total_gates = len(_db["gates"])
    active_alerts = len([a for a in _db["alerts"] if not a.get("resolved", False)])
    
    return {
        "realTimeCrowdDensity": _db["stats"]["realTimeCrowdDensity"],
        "activeAlerts": active_alerts,
        "openGates": open_gates,
        "totalGates": total_gates,
        "currentCapacity": int((open_gates / total_gates) * 100) if total_gates > 0 else 0,
        "lastUpdated": _db["stats"]["lastUpdated"]
    }

def add_chatbot_message(session_id: str, message: str, response: str):
    """Store chatbot conversation."""
    if session_id not in _db["chatbot_sessions"]:
        _db["chatbot_sessions"][session_id] = []
    
    _db["chatbot_sessions"][session_id].append({
        "message": message,
        "response": response,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    })

def add_pa_broadcast(broadcast: Dict):
    """Store PA system broadcast."""
    _db["pa_broadcasts"].append(broadcast)

def get_pa_broadcasts() -> List[Dict]:
    """Get all PA system broadcasts."""
    return _db["pa_broadcasts"]

# Initialize database on module import
initialize_db()

