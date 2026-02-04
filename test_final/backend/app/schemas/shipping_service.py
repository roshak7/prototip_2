# backend/app/schemas/shipping_service.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class ServiceEventType(str, Enum):
    ГАРАНТИЙНЫЙ_РЕМОНТ = "гарантийный_ремонт"
    ПЛАНОВОЕ_ТО = "плановое_ТО"
    ПОСТГАРАНТИЙНЫЙ_РЕМОНТ = "постгарантийный_ремонт"
    КОНСУЛЬТАЦИЯ = "консультация"
    УТИЛИЗАЦИЯ = "утилизация"

# ========== ОТГРУЗКА ==========
class ShippingRecordBase(BaseModel):
    cabinet_id: int
    shipping_date: Optional[datetime] = None
    shipping_document_number: Optional[str] = Field(None, max_length=100)
    transport_company: Optional[str] = None
    waybill_number: Optional[str] = Field(None, max_length=100)
    recipient: Optional[str] = None
    comments: Optional[str] = None

class ShippingRecordCreate(ShippingRecordBase):
    pass

class ShippingRecordUpdate(BaseModel):
    shipping_date: Optional[datetime] = None
    shipping_document_number: Optional[str] = None
    transport_company: Optional[str] = None
    waybill_number: Optional[str] = None
    recipient: Optional[str] = None
    comments: Optional[str] = None

class ShippingRecordResponse(ShippingRecordBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# ========== СЕРВИСНОЕ СОБЫТИЕ ==========
class ServiceEventBase(BaseModel):
    cabinet_id: int
    event_type: ServiceEventType
    event_date: Optional[datetime] = None
    description: Optional[str] = None
    customer_request_date: Optional[datetime] = None
    response_date: Optional[datetime] = None
    completion_date: Optional[datetime] = None
    specialist_user_id: Optional[int] = None
    result: Optional[str] = None
    customer_satisfaction: Optional[int] = None

class ServiceEventCreate(ServiceEventBase):
    pass

class ServiceEventUpdate(BaseModel):
    event_type: Optional[ServiceEventType] = None
    event_date: Optional[datetime] = None
    description: Optional[str] = None
    customer_request_date: Optional[datetime] = None
    response_date: Optional[datetime] = None
    completion_date: Optional[datetime] = None
    specialist_user_id: Optional[int] = None
    result: Optional[str] = None
    customer_satisfaction: Optional[int] = None

class ServiceEventResponse(ServiceEventBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True