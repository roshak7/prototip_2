# backend/app/schemas/contract.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class ZZIStatus(str, Enum):
    ПОЛУЧЕНО = "получено"
    НА_СОГЛАСОВАНИИ = "на согласовании"
    СОГЛАСОВАНО = "согласовано"
    ОТКЛОНЕНО = "отклонено"
    ТРЕБУЕТ_УТОЧНЕНИЯ = "требует уточнения"

# ========== ДОГОВОР ==========
class ContractBase(BaseModel):
    contract_number: str = Field(..., max_length=100)
    section_id: int
    customer_name: Optional[str] = None
    contract_date: Optional[datetime] = None
    contract_amount: Optional[int] = None
    planned_shipment_date: Optional[datetime] = None

class ContractCreate(ContractBase):
    pass

class ContractUpdate(BaseModel):
    customer_name: Optional[str] = None
    contract_date: Optional[datetime] = None
    contract_amount: Optional[int] = None
    planned_shipment_date: Optional[datetime] = None

class ContractResponse(ContractBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# ========== ЗЗИ ==========
class ZZIRecordBase(BaseModel):
    contract_id: int
    zzi_cipher: Optional[str] = Field(None, max_length=100)
    zzi_status: Optional[ZZIStatus] = None
    technical_requirements: Optional[str] = None
    submission_date: Optional[datetime] = None
    approval_date: Optional[datetime] = None
    iterations_count: Optional[int] = 0

class ZZIRecordCreate(ZZIRecordBase):
    pass

class ZZIRecordUpdate(BaseModel):
    zzi_cipher: Optional[str] = None
    zzi_status: Optional[ZZIStatus] = None
    technical_requirements: Optional[str] = None
    submission_date: Optional[datetime] = None
    approval_date: Optional[datetime] = None
    iterations_count: Optional[int] = None

class ZZIRecordResponse(ZZIRecordBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True