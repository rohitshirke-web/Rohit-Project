"""Audit API routes"""
from typing import List
from uuid import UUID
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel

from ..services.audit_service import AuditService

router = APIRouter(prefix="/api/audits", tags=["audits"])


class AuditCreate(BaseModel):
    framework_id: UUID
    library_version_id: UUID
    scope: str
    target_end_date: datetime


class AuditStateTransition(BaseModel):
    reason: str = ""


class AuditResponse(BaseModel):
    audit_id: str
    framework_id: str
    state: str
    scope: str
    created_at: str


def get_db() -> Session:
    """Get database session (stub)"""
    pass


@router.post("", response_model=AuditResponse, status_code=status.HTTP_201_CREATED)
async def create_audit(
    audit_create: AuditCreate,
    db: Session = Depends(get_db),
) -> dict:
    """Create new audit in PLANNED state (AC-02a)"""
    try:
        service = AuditService(db)
        auditor_id = UUID("00000000-0000-0000-0000-000000000000")
        return service.create_audit(
            framework_id=audit_create.framework_id,
            library_version_id=audit_create.library_version_id,
            auditor_id=auditor_id,
            scope=audit_create.scope,
            target_end_date=audit_create.target_end_date,
        )
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/{audit_id}", response_model=dict)
async def get_audit(audit_id: UUID, db: Session = Depends(get_db)) -> dict:
    """Get audit details (AC-02b)"""
    try:
        service = AuditService(db)
        return service.get_audit(audit_id)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.post("/{audit_id}/start", response_model=dict)
async def start_audit(
    audit_id: UUID,
    transition: AuditStateTransition,
    db: Session = Depends(get_db),
) -> dict:
    """Transition audit to IN_PROGRESS (AC-03a)"""
    try:
        service = AuditService(db)
        actor_id = UUID("00000000-0000-0000-0000-000000000000")
        return service.transition_to_in_progress(audit_id, actor_id, transition.reason)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post("/{audit_id}/record-findings", response_model=dict)
async def record_findings(
    audit_id: UUID,
    transition: AuditStateTransition,
    db: Session = Depends(get_db),
) -> dict:
    """Transition audit to FINDINGS_RECORDED (AC-03b)"""
    try:
        service = AuditService(db)
        actor_id = UUID("00000000-0000-0000-0000-000000000000")
        return service.transition_to_findings_recorded(audit_id, actor_id, transition.reason)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post("/{audit_id}/start-remediation", response_model=dict)
async def start_remediation(
    audit_id: UUID,
    transition: AuditStateTransition,
    db: Session = Depends(get_db),
) -> dict:
    """Transition audit to REMEDIATION_IN_PROGRESS (AC-03c)"""
    try:
        service = AuditService(db)
        actor_id = UUID("00000000-0000-0000-0000-000000000000")
        return service.transition_to_remediation_in_progress(audit_id, actor_id, transition.reason)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post("/{audit_id}/close", response_model=dict)
async def close_audit(
    audit_id: UUID,
    transition: AuditStateTransition,
    db: Session = Depends(get_db),
) -> dict:
    """Close audit (AC-03d)"""
    try:
        service = AuditService(db)
        actor_id = UUID("00000000-0000-0000-0000-000000000000")
        return service.close_audit(audit_id, actor_id, transition.reason)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/{audit_id}/transitions", response_model=dict)
async def get_audit_history(audit_id: UUID, db: Session = Depends(get_db)) -> dict:
    """Get audit state transition history (append-only)"""
    try:
        service = AuditService(db)
        transitions = service.get_audit_history(audit_id)
        return {"audit_id": str(audit_id), "transitions": transitions}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
