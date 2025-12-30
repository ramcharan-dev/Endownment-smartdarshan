"""
Pydantic Models for Request/Response Validation
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# Dashboard Models
class DashboardStatsResponse(BaseModel):
    realTimeCrowdDensity: int
    activeAlerts: int
    openGates: int
    totalGates: int
    currentCapacity: int
    lastUpdated: Optional[str] = None

class AlertResponse(BaseModel):
    id: int
    type: str
    message: str
    severity: str
    timestamp: str
    location: Optional[str] = None
    resolved: bool = False

class HeatmapPoint(BaseModel):
    x: int
    y: int
    intensity: int
    label: str
    visitorCount: Optional[int] = None
    timestamp: Optional[str] = None

# Gate Models
class GateResponse(BaseModel):
    id: int
    name: str
    status: str
    location: str
    capacity: int
    currentOccupancy: Optional[int] = None
    lastUpdated: Optional[str] = None

class GateToggleResponse(BaseModel):
    id: int
    status: str
    previousStatus: str
    updatedAt: Optional[str] = None

# Chatbot Models
class ChatbotRequest(BaseModel):
    message: str
    language: str = "en"
    sessionId: Optional[str] = None

class ChatbotResponse(BaseModel):
    response: str
    sessionId: Optional[str] = None
    timestamp: Optional[str] = None

# PA System Models
class PABroadcastRequest(BaseModel):
    message: str
    type: str = "info"  # info, warning, emergency
    priority: Optional[str] = "normal"

class PABroadcastResponse(BaseModel):
    success: bool
    message: str
    timestamp: Optional[str] = None

# Standard API Response Wrapper
class APIResponse(BaseModel):
    success: bool
    data: Optional[dict] = None
    error: Optional[dict] = None

