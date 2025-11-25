from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.models import Bot, OperatorWeight


class BotRepo:
    def get_list(self, db: Session, limit: int = 100, offset: int = 0):
        stmt = select(Bot).offset(offset).limit(limit)
        return db.execute(stmt).scalars().all()

    def get_by_id(self, db: Session, bot_id: int):
        stmt = select(Bot).where(Bot.id == bot_id)
        return db.execute(stmt).scalar_one_or_none()

    def create(self, db: Session, name: str):
        bot = Bot(name=name)
        db.add(bot)
        try:
            db.commit()
            db.refresh(bot)
            return bot
        except Exception as e:
            db.rollback()
            print(e)

    def delete(self, db: Session, bot_id: int):
        stmt = delete(Bot).where(Bot.id == bot_id)
        try:
            db.execute(stmt)
            db.commit()
            return True
        except Exception as e:
            print(e)
            db.rollback()
        return False
    
    def set_operators(self, db: Session, bot_id: int, oper_data: dict):
        weights = [OperatorWeight(operator_id=o['operator_id'], bot_id=bot_id, weight=o['weight']) for o in oper_data]
        db.add_all(weights)
        try:
            db.commit()
            return True
        except Exception as e:
            print(e)
            db.rollback()
        return False

