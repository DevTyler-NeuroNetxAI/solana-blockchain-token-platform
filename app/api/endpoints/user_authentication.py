from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.user_authentication import UserAuthentication, UserAuthenticationCreate, UserAuthenticationUpdate
from app.services.user_authentication_service import UserAuthenticationService

router = APIRouter()

@router.post("/", response_model=UserAuthentication)
def create_user_authentication(
    user_authentication: UserAuthenticationCreate,
    db: Session = Depends(get_db)
):
    service = UserAuthenticationService(db)
    return service.create(user_authentication)

@router.get("/", response_model=List[UserAuthentication])
def read_user_authentications(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    service = UserAuthenticationService(db)
    return service.get_multi(skip=skip, limit=limit)

@router.get("/{user_authentication_id}", response_model=UserAuthentication)
def read_user_authentication(
    user_authentication_id: int,
    db: Session = Depends(get_db)
):
    service = UserAuthenticationService(db)
    user_authentication_obj = service.get(user_authentication_id)
    if user_authentication_obj is None:
        raise HTTPException(status_code=404, detail="UserAuthentication not found")
    return user_authentication_obj

@router.put("/{user_authentication_id}", response_model=UserAuthentication)
def update_user_authentication(
    user_authentication_id: int,
    user_authentication: UserAuthenticationUpdate,
    db: Session = Depends(get_db)
):
    service = UserAuthenticationService(db)
    db_user_authentication = service.get(user_authentication_id)
    if db_user_authentication is None:
        raise HTTPException(status_code=404, detail="UserAuthentication not found")
    return service.update(db_user_authentication, user_authentication)

@router.delete("/{user_authentication_id}", response_model=UserAuthentication)
def delete_user_authentication(
    user_authentication_id: int,
    db: Session = Depends(get_db)
):
    service = UserAuthenticationService(db)
    user_authentication_obj = service.get(user_authentication_id)
    if user_authentication_obj is None:
        raise HTTPException(status_code=404, detail="UserAuthentication not found")
    return service.remove(user_authentication_id)
