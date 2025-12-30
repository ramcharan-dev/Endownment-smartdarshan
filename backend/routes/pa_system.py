"""
PA System Routes
Handles public address system broadcasts.
Used for emergency announcements and general information.
"""

from fastapi import APIRouter
from datetime import datetime
from models import PABroadcastRequest, PABroadcastResponse, APIResponse
from services.mock_db import add_pa_broadcast, get_pa_broadcasts

router = APIRouter()

@router.post("/broadcast", response_model=APIResponse)
async def broadcast_message(request: PABroadcastRequest):
    """
    Broadcast a message through the PA system.
    
    Supports emergency protocols from Dataset PDF:
    - Fire
    - Medical Emergency
    - Crowd Surge/Stampede Prevention
    - Power Failure
    - Natural Calamities
    
    Args:
        request: PABroadcastRequest with message, type, and priority
    
    Returns:
        Confirmation of broadcast
    """
    # Store broadcast record
    # Get current broadcast count for ID generation
    current_broadcasts = get_pa_broadcasts()
    broadcast_id = len(current_broadcasts) + 1
    
    broadcast_record = {
        "id": broadcast_id,
        "message": request.message,
        "type": request.type,
        "priority": request.priority or "normal",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "status": "broadcasted"
    }
    
    add_pa_broadcast(broadcast_record)
    
    # In production, this would trigger actual PA system hardware
    # For MVP, we just log and return success
    
    response = PABroadcastResponse(
        success=True,
        message="Broadcast sent successfully",
        timestamp=broadcast_record["timestamp"]
    )
    
    return APIResponse(
        success=True,
        data=response.dict()
    )

