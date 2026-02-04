# backend/app/schemas/quality_control.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class TestType(str, Enum):
    ПЕРВИЧНЫЙ_КОНТРОЛЬНЫЙ_ТЕСТ = "1КТ"
    ОТК = "ОТК"
    ПРИЕМОСДАТОЧНЫЕ_ИСПЫТАНИЯ = "ПСИ"
    ПРОМЕЖУТОЧНЫЕ_ИСПЫТАНИЯ = "ПИ"

class DefectSeverity(str, Enum):
    КРИТИЧЕСКИЙ = "критический"
    СУЩЕСТВЕННЫЙ = "существенный"
    НЕЗНАЧИТЕЛЬНЫЙ = "незначительный"

# ========== ИСПЫТАНИЕ ==========
class QualityTestBase(BaseModel):
    cabinet_id: int
    test_type: TestType
    test_date: Optional[datetime] = None
    protocol_number: Optional[str] = Field(None, max_length=100)
    result: Optional[bool] = None
    tester_user_id: Optional[int] = None

class QualityTestCreate(QualityTestBase):
    pass

class QualityTestUpdate(BaseModel):
    test_date: Optional[datetime] = None
    protocol_number: Optional[str] = None
    result: Optional[bool] = None
    tester_user_id: Optional[int] = None

class QualityTestResponse(QualityTestBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# ========== ДЕФЕКТ ==========
class DefectBase(BaseModel):
    quality_test_id: int
    defect_description: str
    defect_severity: DefectSeverity
    detected_date: Optional[datetime] = None
    responsible_user_id: Optional[int] = None
    elimination_deadline: Optional[datetime] = None
    elimination_date: Optional[datetime] = None
    is_eliminated: bool = False

class DefectCreate(DefectBase):
    pass

class DefectUpdate(BaseModel):
    defect_description: Optional[str] = None
    defect_severity: Optional[DefectSeverity] = None
    detected_date: Optional[datetime] = None
    responsible_user_id: Optional[int] = None
    elimination_deadline: Optional[datetime] = None
    elimination_date: Optional[datetime] = None
    is_eliminated: Optional[bool] = None

class DefectResponse(DefectBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True