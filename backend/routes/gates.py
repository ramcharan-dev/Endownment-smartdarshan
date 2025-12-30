"""
Gate Management Routes
Handles gate listing and status toggling.
Uses the 4 gates from Dataset PDF: South Raja Gopuram, East Gopuram, West Gopuram, North Gopuram.
"""

from fastapi import APIRouter, HTTPException
from typing import List
from models import GateResponse, GateToggleResponse, APIResponse
from services.mock_db import get_all_gates, get_gate_by_id, update_gate_status

router = APIRouter()

@router.get("", response_model=APIResponse)
async def get_gates():
    """
    Get all gates.
    Returns the 4 gates as specified in Dataset PDF - Page 1:
    1. South Raja Gopuram (Main)
    2. East Gopuram
    3. West Gopuram
    4. North Gopuram (Entry Only)
    """
    gates = get_all_gates()
    
    # Convert to response format
    gate_responses = [
        GateResponse(
            id=gate["id"],
            name=gate["name"],
            status=gate["status"],
            location=gate["location"],
            capacity=gate["capacity"],
            currentOccupancy=gate.get("current_occupancy"),
            lastUpdated=gate.get("lastUpdated")
        ) for gate in gates
    ]
    
    return APIResponse(
        success=True,
        data=[gate.dict() for gate in gate_responses]
    )

@router.post("/{gate_id}/toggle", response_model=APIResponse)
async def toggle_gate(gate_id: int):
    """
    Toggle gate status (open ↔ closed).
    
    Args:
        gate_id: ID of the gate to toggle (1-4 based on dataset)
    
    Returns:
        Updated gate status with previous status
    """
    gate = get_gate_by_id(gate_id)
    
    if not gate:
        raise HTTPException(
            status_code=404,
            detail=f"Gate with ID {gate_id} not found"
        )
    
    # Toggle status
    new_status = "closed" if gate["status"] == "open" else "open"
    result = update_gate_status(gate_id, new_status)
    
    if not result:
        raise HTTPException(
            status_code=500,
            detail="Failed to update gate status"
        )
    
    return APIResponse(
        success=True,
        data=result
    )

