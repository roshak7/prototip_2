# backend/app/schemas/monitoring.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class IndicatorCategory(str, Enum):
    ВРЕМЯ = "время"
    КАЧЕСТВО = "качество"
    СТОИМОСТЬ = "стоимость"
    НАДЕЖНОСТЬ = "надёжность"

class IndicatorType(str, Enum):
    БАЗОВЫЙ = "базовый"
    ДОПОЛНИТЕЛЬНЫЙ = "дополнительный"

class MonitoringIndicatorBase(BaseModel):
    indicator_code: str = Field(..., max_length=100)
    indicator_name: str = Field(..., max_length=255)
    unit_of_measure: Optional[str] = Field(None, max_length=50)
    indicator_type: IndicatorType
    lifecycle_stage: int = Field(..., ge=1, le=7)
    category: IndicatorCategory
    target_value: Optional[float] = None
    warning_threshold: Optional[float] = None
    critical_threshold: Optional[float] = None
    description: Optional[str] = None

class MonitoringIndicatorCreate(MonitoringIndicatorBase):
    pass

class MonitoringIndicatorUpdate(BaseModel):
    indicator_name: Optional[str] = None
    unit_of_measure: Optional[str] = None
    indicator_type: Optional[IndicatorType] = None
    lifecycle_stage: Optional[int] = None
    category: Optional[IndicatorCategory] = None
    target_value: Optional[float] = None
    warning_threshold: Optional[float] = None
    critical_threshold: Optional[float] = None
    description: Optional[str] = None

class MonitoringIndicatorResponse(MonitoringIndicatorBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class IndicatorValueBase(BaseModel):
    indicator_id: int
    cabinet_id: int
    measurement_date: Optional[datetime] = None
    actual_value: float
    status: str
    comments: Optional[str] = None

class IndicatorValueCreate(IndicatorValueBase):
    pass

class IndicatorValueUpdate(BaseModel):
    measurement_date: Optional[datetime] = None
    actual_value: Optional[float] = None
    status: Optional[str] = None
    comments: Optional[str] = None

class IndicatorValueResponse(IndicatorValueBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True