# backend/app/schemas/procurement.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class ProcurementStatus(str, Enum):
    ЗАЯВКА_ОФОРМЛЕНА = "заявка_оформлена"
    В_РАБОТЕ = "в_работе"
    ЗАКАЗАН = "заказан"
    ПОСТАВЛЕН = "поставлен"
    ПРОСРОЧЕН = "просрочен"

class ProcurementRecordBase(BaseModel):
    component_id: int
    procurement_type: Optional[str] = Field(None, max_length=50)
    procurement_status: ProcurementStatus
    order_date: Optional[datetime] = None
    planned_delivery_date: Optional[datetime] = None
    actual_delivery_date: Optional[datetime] = None
    supplier_name: Optional[str] = None
    quantity: Optional[int] = None
    unit_price: Optional[float] = None
    is_defective: bool = False

class ProcurementRecordCreate(ProcurementRecordBase):
    pass

class ProcurementRecordUpdate(BaseModel):
    procurement_type: Optional[str] = None
    procurement_status: Optional[ProcurementStatus] = None
    order_date: Optional[datetime] = None
    planned_delivery_date: Optional[datetime] = None
    actual_delivery_date: Optional[datetime] = None
    supplier_name: Optional[str] = None
    quantity: Optional[int] = None
    unit_price: Optional[float] = None
    is_defective: Optional[bool] = None

class ProcurementRecordResponse(ProcurementRecordBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class WarehouseRecordBase(BaseModel):
    cabinet_id: int
    operation_type: str
    operation_date: Optional[datetime] = None
    location: Optional[str] = None
    packaging_status: bool = False
    documentation_complete: bool = False

class WarehouseRecordCreate(WarehouseRecordBase):
    pass

class WarehouseRecordUpdate(BaseModel):
    operation_type: Optional[str] = None
    operation_date: Optional[datetime] = None
    location: Optional[str] = None
    packaging_status: Optional[bool] = None
    documentation_complete: Optional[bool] = None

class WarehouseRecordResponse(WarehouseRecordBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True