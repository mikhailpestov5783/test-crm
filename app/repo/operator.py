from sqlalchemy import delete, func, select, update
from sqlalchemy.dialects.sqlite import insert
from sqlalchemy.orm import Session

from app.models import Operator, OperatorWeight, Contact

class OperatorRepo:
    def get_list(self, db: Session, limit=100, offset=0):
        stmt = select(Operator).offset(offset).limit(limit)
        return db.execute(stmt).scalars().all()
    
    def create(self, db: Session, name: str, active: bool = True, max_leads: int = 10):
        oper = Operator(
            name=name,
            is_active=active,
            max_leads=max_leads,
        )
        db.add(oper)
        try:
            db.commit()
            db.refresh(oper)
            return oper
        except Exception as e:
            db.rollback()
            print(e)
    
    def delete(self, db: Session, oper_id: int):
        stmt = delete(Operator).where(Operator.id == oper_id)
        try:
            db.execute(stmt)
            db.commit()
            return True
        except Exception as e:
            print(e)
            db.rollback()
        return False
    
    def update(self, db: Session, oper_id: int, fields: dict):
        stmt = update(Operator).where(Operator.id == oper_id).values(**fields)
        try:
            db.execute(stmt)
            db.commit()
            return db.execute(select(Operator).where(Operator.id == oper_id)).scalar_one()
        except Exception as e:
            print(e)
            db.rollback()

    def set_weight(self, db: Session, operator_id: int, bot_id: int, weight: int):
        stmt = insert(OperatorWeight).values(
            operator_id=operator_id,
            bot_id=bot_id,
            weight=weight,
            )
        conf_stmt = stmt.on_conflict_do_update(
            index_elements=[OperatorWeight.operator_id, OperatorWeight.bot_id],
            set_={'weight': weight}
        )
        try:
            db.execute(conf_stmt)
            db.commit()
            return True
        except Exception as e:
            print(e)
            db.rollback()
        return False
    
    def get_available_by_bot(self, db: Session, bot_id):
        stmt = (
            select(Operator)
            .join(OperatorWeight, Operator.id == OperatorWeight.operator_id)
            .where(OperatorWeight.bot_id == bot_id, Operator.is_active.is_(True))
            .outerjoin(Contact, Contact.operator_id == Operator.id)
            .group_by(Operator.id, OperatorWeight.weight)
            .having(func.count(Contact.lead_id) < Operator.max_leads)
            .order_by(OperatorWeight.weight.desc())
        )
        return db.execute(stmt).first()