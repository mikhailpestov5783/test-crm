from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, CheckConstraint, UniqueConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class Operator(Base):
    __tablename__ = "operators"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)
    max_leads = Column(Integer, nullable=False, default=10)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Bot(Base):
    __tablename__ = "bots"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class OperatorWeight(Base):
    __tablename__ = "operator_weights"

    id = Column(Integer, primary_key=True,)
    operator_id = Column(Integer, ForeignKey("operators.id"), nullable=False)
    bot_id = Column(Integer, ForeignKey("bots.id"), nullable=False)
    weight = Column(Integer, nullable=False, default=20)

    __table_args__ = (
        CheckConstraint('weight >= 0 AND weight <= 100', name='check_weight_range'),
        UniqueConstraint('operator_id', 'bot_id')
    )

    operator = relationship("Operator", backref="operator_weights")
    bot = relationship("Bot", backref="operator_weights")


class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True)
    operator_id = Column(Integer, ForeignKey("operators.id"), nullable=False)
    lead_id = Column(Integer, ForeignKey("leads.id"), nullable=False)
    bot_id = Column(Integer, ForeignKey("bots.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    operator = relationship("Operator", backref="contacts")
    lead = relationship("Lead", backref="contacts")
    bot = relationship("Bot", backref="contacts")
