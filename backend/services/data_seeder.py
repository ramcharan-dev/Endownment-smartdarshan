"""
Data Seeder Module
Contains temple profile data derived from the official dataset PDF.
All data is based on Sri Venkateswara Swamy Vari Devasthanam, Dwarakatirumala.
"""

# Temple Profile Data (from Dataset PDF - Page 1)
TEMPLE_PROFILE = {
    "temple_id": "SVSD",
    "name": "Sri Venkateswara Swamy Vari Devasthanam",
    "location": {
        "village_town": "Dwarakatirumala",
        "mandal": "Dwarakatirumala Mandal",
        "district": "Eluru District",
        "state": "Andhra Pradesh",
        "country": "India",
        "geo_coordinates": {
            "latitude": 16.9499,
            "longitude": 81.2991
        }
    },
    "cctv_infrastructure": {
        "total_cameras": 324,
        "camera_type": "4MP IP Cameras, HIKVISION",
        "backup_duration_days": 90,
        "vms": "HikCentral"
    },
    "peak_hours": {
        # Peak hours identified from Dataset PDF - Page 2
        # "Peak hours are identified operationally based on queue waiting time 
        # and real-time crowd conditions. The identified peak period is generally 
        # between 8:00 AM and 1:30 PM."
        "start_time": "08:00",
        "end_time": "13:30",
        "description": "Peak hours based on historical queue waiting time analysis"
    },
    "weather_conditions": {
        # From Dataset PDF - Page 2
        "forecast": "mostly sunny to partly cloudy",
        "temperature_range": {
            "min": 22,
            "max": 29
        },
        "relative_humidity": "60-90%"
    },
    "local_events": [
        "Kalyanotsavams",
        "Mukkoti Ekadasi",
        "Every Saturday",
        "Every Sunday",
        "Dasara",
        "Sankranthi",
        "April to May Month"
    ],
    "emergency_protocols": [
        "Fire",
        "Medical Emergency",
        "Crowd Surge/Stampede Prevention",
        "Power Failure",
        "Natural Calamities"
    ]
}

# Gate Data (from Dataset PDF - Page 1: Entry/Exit Gates)
# All 4 gates as specified in the dataset
GATES_DATA = [
    {
        "id": 1,
        "name": "South Raja Gopuram",
        "type": "Main",
        "status": "open",
        "location": "South Entrance",
        "capacity": 800,  # Estimated based on main gate
        "current_occupancy": 650,
        "entry_exit": "both"  # Main gate typically supports both
    },
    {
        "id": 2,
        "name": "East Gopuram",
        "type": "Standard",
        "status": "open",
        "location": "East Entrance",
        "capacity": 500,
        "current_occupancy": 320,
        "entry_exit": "both"
    },
    {
        "id": 3,
        "name": "West Gopuram",
        "type": "Standard",
        "status": "open",
        "location": "West Entrance",
        "capacity": 500,
        "current_occupancy": 280,
        "entry_exit": "both"
    },
    {
        "id": 4,
        "name": "North Gopuram",
        "type": "Entry Only",
        "status": "open",
        "location": "North Entrance",
        "capacity": 400,
        "current_occupancy": 150,
        "entry_exit": "entry_only"  # As specified in dataset: "Entry Only"
    }
]

def get_temple_profile():
    """Returns the complete temple profile data."""
    return TEMPLE_PROFILE

def get_gates_data():
    """Returns the list of all gates as per the dataset."""
    return GATES_DATA

def get_peak_hours():
    """Returns peak hour configuration from dataset."""
    return TEMPLE_PROFILE["peak_hours"]

