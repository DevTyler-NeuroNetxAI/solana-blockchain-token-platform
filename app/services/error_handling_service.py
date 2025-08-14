from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.error_handling import ErrorHandling
from app.schemas.error_handling import ErrorHandlingCreate, ErrorHandlingUpdate

class ErrorHandlingService:
    def __init__(self, db: Session):
        self.db = db

    def get(self, error_handling_id: int) -> Optional[ErrorHandling]:
        return self.db.query(ErrorHandling).filter(ErrorHandling.id == error_handling_id).first()

    def get_multi(self, skip: int = 0, limit: int = 100) -> List[ErrorHandling]:
        return self.db.query(ErrorHandling).offset(skip).limit(limit).all()

    def create(self, obj_in: ErrorHandlingCreate) -> ErrorHandling:
        db_obj = ErrorHandling(**obj_in.dict())
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def update(self, db_obj: ErrorHandling, obj_in: ErrorHandlingUpdate) -> ErrorHandling:
        update_data = obj_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def remove(self, error_handling_id: int) -> ErrorHandling:
        obj = self.db.query(ErrorHandling).get(error_handling_id)
        self.db.delete(obj)
        self.db.commit()
        return obj
