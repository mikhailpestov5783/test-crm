from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.schemas import Bot, BotCreate, OperatorWeightCreate
from app.database import get_db
from app.repo.bot import BotRepo

router = APIRouter(prefix="/bot", tags=["bot"])
bot_repo = BotRepo()


@router.get("/", response_model=List[Bot])
def get_bots(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Получить список ботов"""
    return bot_repo.get_list(db, limit=limit, offset=skip)


@router.get("/{bot_id}", response_model=Bot)
def get_bot(bot_id: int, db: Session = Depends(get_db)):
    """Получить бота по ID"""
    bot = bot_repo.get_by_id(db, bot_id)
    if bot is None:
        raise HTTPException(status_code=404, detail="Bot not found")
    return bot


@router.post("/add", response_model=Bot)
def create_bot(bot: BotCreate, db: Session = Depends(get_db)):
    """Создать нового бота"""
    db_bot = bot_repo.create(db, name=bot.name)
    if db_bot is None:
        raise HTTPException(status_code=400, detail="Failed to create bot")
    return db_bot


@router.delete("/{bot_id}/delete")
def delete_bot(bot_id: int, db: Session = Depends(get_db)):
    """Удалить бота"""
    success = bot_repo.delete(db, bot_id)
    if not success:
        raise HTTPException(status_code=404, detail="Bot not found or already deleted")
    return {"message": "Bot deleted successfully"}


@router.post("/{bot_id}/set-operators")
def bot_set_operators(bot_id: int, oper_weights: List[OperatorWeightCreate], db: Session = Depends(get_db)):
    """Установить список операторов для бота"""
    oper_weights = [o.model_dump() for o in oper_weights]
    success = bot_repo.set_operators(db, bot_id, oper_weights)
    if not success:
        raise HTTPException(status_code=400, detail="Invalid data")
    return {"message": "Weights set successfully"}

