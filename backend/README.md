# Intelligent Crowd Management Platform - Backend API

FastAPI backend for the Intelligent Crowd Management Platform serving **Sri Venkateswara Swamy Vari Devasthanam, Dwarakatirumala**.

## 🏛️ Temple Information

- **Temple Name:** Sri Venkateswara Swamy Vari Devasthanam
- **Location:** Dwarakatirumala, Eluru District, Andhra Pradesh
- **Coordinates:** 16.9499° N, 81.2991° E
- **Gates:** 4 (South Raja Gopuram, East Gopuram, West Gopuram, North Gopuram)
- **CCTV Cameras:** 324 Hikvision IP Cameras
- **Peak Hours:** 08:00 AM - 01:30 PM (based on historical data)

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Server

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- **API:** http://localhost:8000
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## 📡 API Endpoints

### Dashboard

- `GET /dashboard/stats` - Get real-time dashboard statistics
- `GET /dashboard/alerts` - Get active alerts (auto-triggers during peak hours 08:00-13:30)
- `GET /dashboard/heatmap` - Get heatmap data for visualization

### Gate Management

- `GET /gates` - List all 4 gates
- `POST /gates/{id}/toggle` - Toggle gate status (open/closed)

### Chatbot

- `POST /chatbot/message` - Send message to devotee assistance chatbot

### PA System

- `POST /pa-system/broadcast` - Broadcast message through PA system

## 🗄️ Data Source

All data is seeded from the official temple dataset PDF:
- Gate information (4 gates as specified)
- Peak hour logic (08:00-13:30)
- Temple profile and infrastructure details
- Emergency protocols

## 🏗️ Project Structure

```
backend/
├── main.py                 # FastAPI application entry point
├── models.py              # Pydantic request/response models
├── requirements.txt       # Python dependencies
├── routes/
│   ├── dashboard.py       # Dashboard endpoints
│   ├── gates.py           # Gate management endpoints
│   ├── chatbot.py         # Chatbot endpoints
│   └── pa_system.py       # PA system endpoints
└── services/
    ├── data_seeder.py     # Temple data from PDF dataset
    └── mock_db.py         # In-memory database simulation
```

## 🔧 Configuration

### CORS

CORS is configured to allow requests from:
- `http://localhost:5173` (Vite default)
- `http://localhost:3000` (Alternative frontend port)

To modify CORS settings, edit `main.py`.

## 📊 Data Logic

### Peak Hour Alerts

The system automatically generates "High Footfall" alerts when the current time is between **08:00-13:30** (peak hours from dataset). This logic is implemented in `routes/dashboard.py`.

### Mock Data

- **Crowd Density:** Defaults to ~2,500 (configurable in `services/mock_db.py`)
- **Gates:** 4 gates initialized from dataset
- **Heatmap:** Pre-seeded with 6 location points

## 🧪 Testing

Test the API using Swagger UI at http://localhost:8000/docs or use curl:

```bash
# Get dashboard stats
curl http://localhost:8000/dashboard/stats

# Get gates
curl http://localhost:8000/gates

# Toggle gate
curl -X POST http://localhost:8000/gates/1/toggle
```

## 📝 Notes

- This is an MVP implementation using in-memory storage
- In production, replace `services/mock_db.py` with a proper database (PostgreSQL/MongoDB)
- All timestamps are in ISO 8601 format (UTC)
- The chatbot is a simple echo bot; integrate with AI/ML service for production

## 🔐 Security

For production:
- Implement authentication/authorization
- Add rate limiting
- Use environment variables for configuration
- Enable HTTPS
- Add input validation and sanitization

## 📄 License

Part of the Intelligent Crowd Management Platform project.

