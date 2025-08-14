from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.api_documentation import ApiDocumentation, ApiDocumentationCreate, ApiDocumentationUpdate
from app.services.api_documentation_service import ApiDocumentationService

router = APIRouter()

@router.post("/", response_model=ApiDocumentation)
def create_api_documentation(
    api_documentation: ApiDocumentationCreate,
    db: Session = Depends(get_db)
):
    service = ApiDocumentationService(db)
    return service.create(api_documentation)

@router.get("/", response_model=List[ApiDocumentation])
def read_api_documentations(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    service = ApiDocumentationService(db)
    return service.get_multi(skip=skip, limit=limit)

@router.get("/{api_documentation_id}", response_model=ApiDocumentation)
def read_api_documentation(
    api_documentation_id: int,
    db: Session = Depends(get_db)
):
    service = ApiDocumentationService(db)
    api_documentation_obj = service.get(api_documentation_id)
    if api_documentation_obj is None:
        raise HTTPException(status_code=404, detail="ApiDocumentation not found")
    return api_documentation_obj

@router.put("/{api_documentation_id}", response_model=ApiDocumentation)
def update_api_documentation(
    api_documentation_id: int,
    api_documentation: ApiDocumentationUpdate,
    db: Session = Depends(get_db)
):
    service = ApiDocumentationService(db)
    db_api_documentation = service.get(api_documentation_id)
    if db_api_documentation is None:
        raise HTTPException(status_code=404, detail="ApiDocumentation not found")
    return service.update(db_api_documentation, api_documentation)

@router.delete("/{api_documentation_id}", response_model=ApiDocumentation)
def delete_api_documentation(
    api_documentation_id: int,
    db: Session = Depends(get_db)
):
    service = ApiDocumentationService(db)
    api_documentation_obj = service.get(api_documentation_id)
    if api_documentation_obj is None:
        raise HTTPException(status_code=404, detail="ApiDocumentation not found")
    return service.remove(api_documentation_id)
