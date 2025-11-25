from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas import Lead, LeadCreate, Contact, ContactCreate
from app.database import get_db
from app.repo.lead import LeadRepo
from app.repo.operator import OperatorRepo

router = APIRouter(prefix="/lead", tags=["lead"])
lead_repo = LeadRepo()


@router.post("/add", response_model=Lead)
def create_lead(lead: LeadCreate, db: Session = Depends(get_db)):
    """Создать нового лида"""
    db_lead = lead_repo.create(db, lead.name, lead.phone)
    if db_lead is None:
        raise HTTPException(status_code=400, detail="Failed to create lead")
    return db_lead


@router.get("/", response_model=Lead)
def get_lead(phone: str, db: Session = Depends(get_db)):
    """Получить лида по номеру телефона"""
    lead = lead_repo.get_by_phone(db, phone)
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    return lead


@router.post("/contact", response_model=Contact)
def create_contact(contact: ContactCreate, db: Session = Depends(get_db)):
    """Зарегистрировать обращение"""
    oper_repo = OperatorRepo()
    available_oper = oper_repo.get_available_by_bot(db, contact.bot_id)
    if not available_oper:
        raise HTTPException(status_code=400, detail="There are no available operators")
    db_contact = lead_repo.contact(db, contact.lead_id, contact.bot_id, available_oper[0].id)
    if db_contact is None:
        raise HTTPException(status_code=400, detail="Failed to create contact")
    return db_contact

