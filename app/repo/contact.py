from typing import Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Contact


class ContactRepo:
    def get_list(
        self,
        db: Session,
        *,
        operator_id: Optional[int] = None,
        bot_id: Optional[int] = None,
        limit: int = 100,
        offset: int = 0,
    ):
        stmt = select(Contact)
        if operator_id is not None:
            stmt = stmt.where(Contact.operator_id == operator_id)
        if bot_id is not None:
            stmt = stmt.where(Contact.bot_id == bot_id)
        stmt = stmt.offset(offset).limit(limit)
        return db.execute(stmt).scalars().all()

