from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas import OperatorCreate, Operator
from app.database import get_db
from app.repo.operator import OperatorRepo

router = APIRouter(prefix="/operator", tags=["operator"])
repo = OperatorRepo()


@router.get("/", response_model=List[Operator])
def get_operators(offset: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Получить список операторов"""
    operators = repo.get_list(db, limit, offset)
    return operators


@router.post("/add", response_model=Operator)
def create_operator(operator: OperatorCreate, db: Session = Depends(get_db)):
    """Создать нового оператора"""
    db_operator = repo.create(db, operator.name, operator.is_active, operator.max_leads)
    if db_operator:
        return db_operator
    else:
        raise HTTPException(status_code=400, detail="Invalid data")


@router.delete("/{operator_id}/delete")
def delete_operator(operator_id: int, db: Session = Depends(get_db)):
    """Удалить оператора"""
    success = repo.delete(db, operator_id)
    if not success:
        raise HTTPException(status_code=404, detail="Operator not found")

    return {"message": "Operator deleted successfully"}


@router.patch("/{operator_id}/set-active", response_model=Operator)
def operator_set_active(operator_id: int, active: bool, db: Session = Depends(get_db)):
    """Установить активность оператора"""
    oper = repo.update(db, operator_id, {'is_active': active})
    if not oper:
        raise HTTPException(status_code=404, detail="Operator not found")
    return oper


@router.patch("/{operator_id}/set-max-leads", response_model=Operator)
def operator_set_max_leads(operator_id: int, max_leads: int, db: Session = Depends(get_db)):
    """Установить максимальную загрузку оператора"""
    oper = repo.update(db, operator_id, {'max_leads': max_leads})
    if not oper:
        raise HTTPException(status_code=404, detail="Operator not found")
    return oper


@router.put("/{operator_id}/set-weight")
def operator_set_weight(operator_id: int, bot_id: int, weight: int, db: Session = Depends(get_db)):
    """Установить вес оператора для бота"""
    success = repo.set_weight(db, operator_id, bot_id, weight)
    if not success:
        raise HTTPException(status_code=400, detail="Invalid data")
    return {"message": "Weight updated successfully"}
