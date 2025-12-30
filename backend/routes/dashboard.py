"""
Dashboard Routes
Handles dashboard statistics, alerts, and heatmap data.
"""

from fastapi import APIRouter, HTTPException
from datetime import datetime, time
from typing import List
from models import DashboardStatsResponse, AlertResponse, HeatmapPoint, APIResponse
from services.mock_db import get_stats, get_alerts, add_alert, get_heatmap_data
from services.data_seeder import get_peak_hours

router = APIRouter()

def is_peak_hour() -> bool:
    """
    Check if current time falls within peak hours.
    Uses peak hour logic from Dataset PDF - Page 2:
    "Peak hours are identified operationally based on queue waiting time 
    and real-time crowd conditions. The identified peak period is generally 
    between 8:00 AM and 1:30 PM."
    """
    peak_hours = get_peak_hours()
    current_time = datetime.now().time()
    
    # Parse peak hours (08:00 to 13:30)
    start_hour, start_min = map(int, peak_hours["start_time"].split(":"))
    end_hour, end_min = map(int, peak_hours["end_time"].split(":"))
    
    peak_start = time(start_hour, start_min)  # 08:00
    peak_end = time(end_hour, end_min)  # 13:30
    
    return peak_start <= current_time <= peak_end

@router.get("/stats", response_model=APIResponse)
async def get_dashboard_stats():
    """
    Get real-time dashboard statistics.
    Returns crowd density (mocked around 2,500 as per requirements),
    active alerts count, and gate status information.
    """
    stats = get_stats()
    
    return APIResponse(
        success=True,
        data=stats
    )

@router.get("/alerts", response_model=APIResponse)
async def get_alerts():
    """
    Get all active alerts.
    
    CRITICAL LOGIC: If current time is between 08:00-13:30 (peak hours from Dataset),
    automatically adds a "High Footfall" alert based on historical data analysis.
    """
    alerts = get_alerts()
    
    # Peak hour alert logic (from Dataset PDF - Page 2)
    # Automatically trigger "High Footfall" alert during peak hours
    if is_peak_hour():
        # Check if peak hour alert already exists
        peak_alert_exists = any(
            alert.get("type") == "high_footfall" and not alert.get("resolved", False)
            for alert in alerts
        )
        
        if not peak_alert_exists:
            peak_alert = {
                "id": len(alerts) + 1,
                "type": "high_footfall",
                "message": "High footfall detected during peak hours (08:00-13:30). Please monitor crowd density closely.",
                "severity": "high",
                "timestamp": datetime.utcnow().isoformat() + "Z",
                "location": "Temple Premises",
                "resolved": False
            }
            add_alert(peak_alert)
            alerts.append(peak_alert)
    
    # Return all active (unresolved) alerts
    active_alerts = [
        AlertResponse(**alert) for alert in alerts 
        if not alert.get("resolved", False)
    ]
    
    return APIResponse(
        success=True,
        data=[alert.dict() for alert in active_alerts]
    )

@router.get("/heatmap", response_model=APIResponse)
async def get_heatmap():
    """
    Get heatmap data for temple layout visualization.
    Returns X/Y coordinates with intensity values for different areas.
    """
    heatmap_data = get_heatmap_data()
    
    # Add timestamp to each point
    current_timestamp = datetime.utcnow().isoformat() + "Z"
    for point in heatmap_data:
        point["timestamp"] = current_timestamp
    
    return APIResponse(
        success=True,
        data=heatmap_data
    )

