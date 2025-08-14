from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.api_documentation import ApiDocumentation
from app.schemas.api_documentation import ApiDocumentationCreate, ApiDocumentationUpdate

class ApiDocumentationService:
    def __init__(self, db: Session):
        self.db = db

    def get(self, api_documentation_id: int) -> Optional[ApiDocumentation]:
        return self.db.query(ApiDocumentation).filter(ApiDocumentation.id == api_documentation_id).first()

    def get_multi(self, skip: int = 0, limit: int = 100) -> List[ApiDocumentation]:
        return self.db.query(ApiDocumentation).offset(skip).limit(limit).all()

    def create(self, obj_in: ApiDocumentationCreate) -> ApiDocumentation:
        db_obj = ApiDocumentation(**obj_in.dict())
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def update(self, db_obj: ApiDocumentation, obj_in: ApiDocumentationUpdate) -> ApiDocumentation:
        update_data = obj_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def remove(self, api_documentation_id: int) -> ApiDocumentation:
        obj = self.db.query(ApiDocumentation).get(api_documentation_id)
        self.db.delete(obj)
        self.db.commit()
        return obj
