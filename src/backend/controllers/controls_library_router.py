"""Controls library API routes"""
from typing import List
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel

from ..services.controls_library_service import ControlLibraryService

router = APIRouter(prefix="/api/controls", tags=["controls"])


class ControlFrameworkCreate(BaseModel):
    name: str
    description: str


class ControlLibraryCreate(BaseModel):
    framework_id: UUID


class ControlCreate(BaseModel):
    control_id: str
    category: str
    description: str
    default_severity: str


class FrameworkResponse(BaseModel):
    framework_id: str
    name: str
    description: str
    status: str


class ControlResponse(BaseModel):
    control_id: str
    category: str
    description: str
    default_severity: str


class ControlLibraryResponse(BaseModel):
    library_id: str
    framework_id: str
    version: int
    status: str
    created_at: str
    published_at: str = None


def get_db() -> Session:
    """Get database session (stub - will be implemented with actual DB)"""
    pass


@router.post("/frameworks", response_model=FrameworkResponse, status_code=status.HTTP_201_CREATED)
async def create_framework(
    framework: ControlFrameworkCreate,
    db: Session = Depends(get_db),
) -> dict:
    """Create a new control framework (AC-01a)"""
    service = ControlLibraryService(db)
    return service.create_framework(framework.name, framework.description)


@router.get("/frameworks", response_model=List[FrameworkResponse])
async def list_frameworks(db: Session = Depends(get_db)) -> List[dict]:
    """List all control frameworks"""
    service = ControlLibraryService(db)
    return service.list_frameworks()


@router.get("/frameworks/{framework_id}", response_model=FrameworkResponse)
async def get_framework(framework_id: UUID, db: Session = Depends(get_db)) -> dict:
    """Get control framework details"""
    try:
        service = ControlLibraryService(db)
        return service.get_framework(framework_id)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.post("/libraries", response_model=ControlLibraryResponse, status_code=status.HTTP_201_CREATED)
async def create_library(
    lib_create: ControlLibraryCreate,
    db: Session = Depends(get_db),
) -> dict:
    """Create a new draft control library (AC-01b)"""
    try:
        service = ControlLibraryService(db)
        user_id = UUID("00000000-0000-0000-0000-000000000000")
        return service.create_library(lib_create.framework_id, user_id)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/libraries/{library_id}", response_model=ControlLibraryResponse)
async def get_library(library_id: UUID, db: Session = Depends(get_db)) -> dict:
    """Get control library details"""
    try:
        service = ControlLibraryService(db)
        return service.get_library(library_id)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.post("/libraries/{library_id}/controls", response_model=ControlResponse, status_code=status.HTTP_201_CREATED)
async def add_control(
    library_id: UUID,
    control: ControlCreate,
    db: Session = Depends(get_db),
) -> dict:
    """Add control to draft library (AC-01c)"""
    try:
        service = ControlLibraryService(db)
        return service.add_control_to_library(
            library_id,
            control.control_id,
            control.category,
            control.description,
            control.default_severity,
        )
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.post("/libraries/{library_id}/publish", response_model=ControlLibraryResponse)
async def publish_library(library_id: UUID, db: Session = Depends(get_db)) -> dict:
    """Publish control library - makes it immutable (AC-01d)"""
    try:
        service = ControlLibraryService(db)
        return service.publish_library(library_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/frameworks/{framework_id}/published-controls", response_model=dict)
async def get_published_controls(framework_id: UUID, db: Session = Depends(get_db)) -> dict:
    """Retrieve published controls for framework (AC-01f)"""
    try:
        service = ControlLibraryService(db)
        return service.get_published_controls_by_framework(framework_id)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/libraries/{library_id}/versions", response_model=dict)
async def list_library_versions(library_id: UUID, db: Session = Depends(get_db)) -> dict:
    """List all versions of library for framework (AC-01e support)"""
    try:
        service = ControlLibraryService(db)
        return {"versions": service.list_library_versions(library_id)}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
