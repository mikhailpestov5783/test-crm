from sqlalchemy import delete, select
from sqlalchemy.orm import Session, selectinload

from app.models import Contact, Lead


class LeadRepo:
    def get_list(self, db: Session, limit: int = 100, offset: int = 0):
        stmt = select(Lead).offset(offset).limit(limit)
        return db.execute(stmt).scalars().all()

    def get_by_id(self, db: Session, lead_id: int):
        stmt = select(Lead).where(Lead.id == lead_id)
        return db.execute(stmt).scalar_one_or_none()
    
    def get_by_phone(self, db: Session, phone: str):
        stmt = select(Lead).where(Lead.phone == phone)
        return db.execute(stmt).scalar_one_or_none()

    def get_with_contacts(self, db: Session, limit: int = 100, offset: int = 0):
        stmt = (
            select(Lead)
            .options(selectinload(Lead.contacts))
            .offset(offset)
            .limit(limit)
        )
        return db.execute(stmt).scalars().all()

    def create(self, db: Session, name: str, phone: str):
        lead = Lead(name=name, phone=phone)
        db.add(lead)
        try:
            db.commit()
            db.refresh(lead)
            return lead
        except Exception as exc:
            db.rollback()
            print(exc)

    def delete(self, db: Session, lead_id: int):
        stmt = delete(Lead).where(Lead.id == lead_id)
        try:
            db.execute(stmt)
            db.commit()
            return True
        except Exception as exc:
            print(exc)
            db.rollback()
        return False
    
    def contact(self, db: Session, lead_id: int, bot_id: int, oper_id: int):
        cont = Contact(lead_id=lead_id, bot_id=bot_id, operator_id=oper_id)
        db.add(cont)
        try:
            db.commit()
            db.refresh(cont)
            return cont
        except Exception as exc:
            db.rollback()
            print(exc)

