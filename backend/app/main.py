"""
AgriSync AI - Main Application Entry Point

FastAPI application for agricultural demand forecasting.
Phase 1: Demand Forecasting Engine
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.routers import forecast
from app.ml.forecast_model import get_model


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan manager for startup and shutdown tasks.
    
    Loads ML model into memory at startup for faster inference.
    """
    # Startup
    print(f"🚀 Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    print("📊 Loading demand forecasting model...")
    
    # Initialize model (loads once at startup)
    model = get_model()
    
    if model.is_trained:
        print("✅ Model loaded successfully")
    else:
        print("⚠️  Model initialization failed")
    
    print(f"🌐 API available at {settings.API_V1_PREFIX}")
    
    yield
    
    # Shutdown
    print("👋 Shutting down AgriSync AI")


# Initialize FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="""
    AgriSync AI provides intelligent demand forecasting for agricultural markets.
    
    ## Features
    * 30-day demand predictions
    * Seasonal trend analysis
    * Festival and temperature adjustments
    * Confidence scoring
    
    ## Phase 1: Demand Forecasting Engine
    Built with FastAPI and scikit-learn for lightweight, production-ready predictions.
    """,
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# CORS middleware (configure as needed for production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Update with specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(
    forecast.router,
    prefix=settings.API_V1_PREFIX
)


@app.get("/")
async def root():
    """Root endpoint - API information"""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "docs": "/docs",
        "api_prefix": settings.API_V1_PREFIX
    }


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": settings.APP_VERSION
    }


if __name__ == "__main__":
    import uvicorn
    
    # Run application
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True  # Enable auto-reload during development
    )
