"""
Chatbot Routes
Handles devotee assistance chatbot interactions.
Simple echo bot implementation for MVP.
"""

from fastapi import APIRouter
from datetime import datetime
import uuid
from models import ChatbotRequest, ChatbotResponse, APIResponse
from services.mock_db import add_chatbot_message

router = APIRouter()

def generate_response(message: str, language: str) -> str:
    """
    Simple echo bot logic.
    In production, this would integrate with an AI/ML service.
    """
    message_lower = message.lower()
    
    # Basic keyword matching for common queries
    if any(word in message_lower for word in ["timing", "time", "open", "close", "hours"]):
        return "The temple is open from 5:00 AM to 10:00 PM daily. During festivals, timings may vary."
    
    elif any(word in message_lower for word in ["darshan", "queue", "wait"]):
        return "Darshan queues are managed through the main entrance. Current wait time varies based on crowd density. Please check the dashboard for real-time updates."
    
    elif any(word in message_lower for word in ["gate", "entrance", "entry"]):
        return "The temple has 4 gates: South Raja Gopuram (Main), East Gopuram, West Gopuram, and North Gopuram (Entry Only)."
    
    elif any(word in message_lower for word in ["parking", "vehicle"]):
        return "Parking facilities are available near the temple premises. Please follow the security personnel's instructions."
    
    elif any(word in message_lower for word in ["prasadam", "prasad", "food"]):
        return "Prasadam counters and Annadanam halls are available within the temple premises. Please check with the temple administration for timings."
    
    elif any(word in message_lower for word in ["emergency", "help", "medical"]):
        return "For emergencies, please contact the temple security immediately. Medical first aid facilities are available on the premises."
    
    elif any(word in message_lower for word in ["festival", "event", "special"]):
        return "The temple hosts various festivals including Kalyanotsavams, Mukkoti Ekadasi, Dasara, and Sankranthi. Special arrangements are made during these occasions."
    
    else:
        return f"Thank you for your query. For specific information about Sri Venkateswara Swamy Vari Devasthanam, Dwarakatirumala, please contact the temple administration or visit the information desk."

@router.post("/message", response_model=APIResponse)
async def send_chatbot_message(request: ChatbotRequest):
    """
    Send a message to the chatbot and receive a response.
    
    Args:
        request: ChatbotRequest with message and language
    
    Returns:
        ChatbotResponse with AI-generated response
    """
    # Generate or use existing session ID
    session_id = request.sessionId or str(uuid.uuid4())
    
    # Generate response
    response_text = generate_response(request.message, request.language)
    
    # Store conversation (for future context/history)
    add_chatbot_message(session_id, request.message, response_text)
    
    response = ChatbotResponse(
        response=response_text,
        sessionId=session_id,
        timestamp=datetime.utcnow().isoformat() + "Z"
    )
    
    return APIResponse(
        success=True,
        data=response.dict()
    )

