from pydantic import BaseModel, ConfigDict, Field
from typing import List
from datetime import datetime


class OperatorBase(BaseModel):
    name: str
    is_active: bool = True
    max_leads: int


class OperatorCreate(OperatorBase):
    pass


class Operator(OperatorBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime


class LeadBase(BaseModel):
    name: str
    phone: str


class LeadCreate(LeadBase):
    pass


class Lead(LeadBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime


class BotBase(BaseModel):
    name: str


class BotCreate(BotBase):
    pass


class Bot(BotBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime


class OperatorWeightBase(BaseModel):
    operator_id: int
    weight: int = Field(ge=0, le=100)


class OperatorWeightCreate(OperatorWeightBase):
    pass


class OperatorWeight(OperatorWeightBase):
    model_config = ConfigDict(from_attributes=True)
    bot_id: int
    id: int


class ContactBase(BaseModel):
    operator_id: int
    lead_id: int
    bot_id: int


class ContactCreate(BaseModel):
    lead_id: int
    bot_id: int


class Contact(ContactBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime


class LeadWithContacts(Lead):
    contacts: List[Contact] = Field(default_factory=list)
