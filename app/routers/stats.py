from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List, Optional

from app.schemas import Contact, LeadWithContacts
from app.database import get_db
from app.repo.lead import LeadRepo
from app.repo.contact import ContactRepo

router = APIRouter(prefix="/stats", tags=["stats"])
lead_repo = LeadRepo()
contact_repo = ContactRepo()


@router.get("/leads", response_model=List[LeadWithContacts])
def get_leads_with_contacts(
    offset: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Получить список лидов со связанными обращениями"""
    return lead_repo.get_with_contacts(db, limit=limit, offset=offset)


@router.get("/contacts", response_model=List[Contact])
def get_contacts(
    operator_id: Optional[int] = None,
    bot_id: Optional[int] = None,
    offset: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Получить список контактов с фильтрацией по операторам и ботам"""
    return contact_repo.get_list(
        db,
        operator_id=operator_id,
        bot_id=bot_id,
        limit=limit,
        offset=offset,
    )

