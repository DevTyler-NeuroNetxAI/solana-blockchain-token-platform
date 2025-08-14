from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.user_authentication import UserAuthentication
from app.schemas.user_authentication import UserAuthenticationCreate, UserAuthenticationUpdate

class UserAuthenticationService:
    def __init__(self, db: Session):
        self.db = db

    def get(self, user_authentication_id: int) -> Optional[UserAuthentication]:
        return self.db.query(UserAuthentication).filter(UserAuthentication.id == user_authentication_id).first()

    def get_multi(self, skip: int = 0, limit: int = 100) -> List[UserAuthentication]:
        return self.db.query(UserAuthentication).offset(skip).limit(limit).all()

    def create(self, obj_in: UserAuthenticationCreate) -> UserAuthentication:
        db_obj = UserAuthentication(**obj_in.dict())
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def update(self, db_obj: UserAuthentication, obj_in: UserAuthenticationUpdate) -> UserAuthentication:
        update_data = obj_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def remove(self, user_authentication_id: int) -> UserAuthentication:
        obj = self.db.query(UserAuthentication).get(user_authentication_id)
        self.db.delete(obj)
        self.db.commit()
        return obj
