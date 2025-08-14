from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.error_handling import ErrorHandling, ErrorHandlingCreate, ErrorHandlingUpdate
from app.services.error_handling_service import ErrorHandlingService

router = APIRouter()

@router.post("/", response_model=ErrorHandling)
def create_error_handling(
    error_handling: ErrorHandlingCreate,
    db: Session = Depends(get_db)
):
    service = ErrorHandlingService(db)
    return service.create(error_handling)

@router.get("/", response_model=List[ErrorHandling])
def read_error_handlings(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    service = ErrorHandlingService(db)
    return service.get_multi(skip=skip, limit=limit)

@router.get("/{error_handling_id}", response_model=ErrorHandling)
def read_error_handling(
    error_handling_id: int,
    db: Session = Depends(get_db)
):
    service = ErrorHandlingService(db)
    error_handling_obj = service.get(error_handling_id)
    if error_handling_obj is None:
        raise HTTPException(status_code=404, detail="ErrorHandling not found")
    return error_handling_obj

@router.put("/{error_handling_id}", response_model=ErrorHandling)
def update_error_handling(
    error_handling_id: int,
    error_handling: ErrorHandlingUpdate,
    db: Session = Depends(get_db)
):
    service = ErrorHandlingService(db)
    db_error_handling = service.get(error_handling_id)
    if db_error_handling is None:
        raise HTTPException(status_code=404, detail="ErrorHandling not found")
    return service.update(db_error_handling, error_handling)

@router.delete("/{error_handling_id}", response_model=ErrorHandling)
def delete_error_handling(
    error_handling_id: int,
    db: Session = Depends(get_db)
):
    service = ErrorHandlingService(db)
    error_handling_obj = service.get(error_handling_id)
    if error_handling_obj is None:
        raise HTTPException(status_code=404, detail="ErrorHandling not found")
    return service.remove(error_handling_id)
