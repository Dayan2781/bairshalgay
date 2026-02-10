"""
БайрШалгая - Main Application
FastAPI Backend Server
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import settings
from routers import auth_router

# FastAPI app үүсгэх
app = FastAPI(
    title="БайрШалгая API",
    description="Үл хөдлөх хөрөнгийн баталгаажуулалт систем",
    version="1.0.0",
    debug=settings.DEBUG
)

# CORS тохиргоо - ЧУХАЛ!
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Бүх origin зөвшөөрөх (development-д)
    allow_credentials=True,
    allow_methods=["*"],  # Бүх HTTP method
    allow_headers=["*"],  # Бүх header
)

# Routers холбох - PREFIX анхаарах!
app.include_router(
    auth_router,
    prefix="/api/auth",  # /api/auth prefix
    tags=["Authentication"]
)

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "БайрШалгая API",
        "version": "1.0.0",
        "status": "running"
    }

# Health check
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "database": "connected" if settings.SUPABASE_URL else "not configured"
    }

# Server ажиллуулах
if __name__ == "__main__":
    import uvicorn
    
    print(f"""
    ╔══════════════════════════════════════════╗
    ║       БайрШалгая API Server              ║
    ╠══════════════════════════════════════════╣
    ║  Server: http://localhost:{settings.API_PORT}        ║
    ║  Docs:   http://localhost:{settings.API_PORT}/docs   ║
    ║  Status: Running                         ║
    ╚══════════════════════════════════════════╝
    """)
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=settings.API_PORT,
        reload=settings.DEBUG
    )