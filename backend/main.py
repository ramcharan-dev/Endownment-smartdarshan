"""
FastAPI Main Application
Intelligent Crowd Management Platform - Backend API
Temple: Sri Venkateswara Swamy Vari Devasthanam, Dwarakatirumala
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import dashboard, gates, chatbot, pa_system

# Initialize FastAPI app
app = FastAPI(
    title="Intelligent Crowd Management Platform API",
    description="Backend API for Sri Venkateswara Swamy Vari Devasthanam (Dwarakatirumala) Crowd Management System",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS Configuration
# Frontend runs on http://localhost:5173 (Vite default port)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Frontend development server
        "http://localhost:3000",   # Alternative frontend port
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
app.include_router(gates.router, prefix="/gates", tags=["Gates"])
app.include_router(chatbot.router, prefix="/chatbot", tags=["Chatbot"])
app.include_router(pa_system.router, prefix="/pa-system", tags=["PA System"])

@app.get("/")
async def root():
    """Root endpoint - API health check."""
    return {
        "message": "Intelligent Crowd Management Platform API",
        "temple": "Sri Venkateswara Swamy Vari Devasthanam, Dwarakatirumala",
        "status": "operational",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

