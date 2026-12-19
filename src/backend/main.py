"""SecureGate FastAPI Application"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .controllers.controls_library_router import router as controls_router
from .controllers.audit_router import router as audit_router

app = FastAPI(
    title="SecureGate GRC Platform",
    description="Enterprise compliance audit and remediation platform",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(controls_router)
app.include_router(audit_router)


@app.get("/health")
async def health_check() -> dict:
    """Health check endpoint"""
    return {"status": "healthy"}


@app.get("/")
async def root() -> dict:
    """Root endpoint"""
    return {
        "name": "SecureGate",
        "version": "0.1.0",
        "docs": "/docs",
    }
