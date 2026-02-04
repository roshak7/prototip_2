# backend/app/schemas/product_hierarchy.py
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum

class SafetyClass(str, Enum):
    CLASS_1 = "1"
    CLASS_2 = "2"
    CLASS_3 = "3"
    CLASS_4 = "4"

class QARequirement(str, Enum):
    LOW = "низкий"
    MEDIUM = "средний"
    HIGH = "высокий"
    CRITICAL = "критический"

class CabinetType(str, Enum):
    ШКАФ_УПРАВЛЕНИЯ = "Шкаф управления"
    РАСПРЕДЕЛИТЕЛЬНЫЙ_ШКАФ = "Распределительный шкаф"
    ШКАФ_АВТОМАТИКИ = "Шкаф автоматики"
    ШКАФ_ПИТАНИЯ = "Шкаф питания"
    ШКАФ_СИГНАЛИЗАЦИИ = "Шкаф сигнализации"

class NodeType(str, Enum):
    СИЛОВОЙ_УЗЕЛ = "Силовой узел"
    КОНТРОЛЬНЫЙ_УЗЕЛ = "Контрольный узел"
    КОММУТАЦИОННЫЙ_УЗЕЛ = "Коммутационный узел"
    ИНДИКАТОРНЫЙ_УЗЕЛ = "Индикаторный узел"
    ЗАЩИТНЫЙ_УЗЕЛ = "Защитный узел"

class ComponentType(str, Enum):
    ПКИ = "ПКИ"
    ДСЕ = "ДСЕ"

# ========== СЕКЦИЯ ==========
class SectionBase(BaseModel):
    identifier: str = Field(..., max_length=50)
    contract_number: Optional[str] = Field(None, max_length=100)
    zzi_cipher: Optional[str] = Field(None, max_length=100)
    zzi_status: Optional[str] = Field(None, max_length=50)
    planned_shipment_date: Optional[datetime] = None
    actual_shipment_date: Optional[datetime] = None
    safety_class: Optional[SafetyClass] = None
    qa_level: Optional[QARequirement] = None
    building_energy_block: Optional[str] = Field(None, max_length=200)
    kks_code: Optional[str] = Field(None, max_length=9)

class SectionCreate(SectionBase):
    pass

class SectionUpdate(BaseModel):
    contract_number: Optional[str] = None
    zzi_cipher: Optional[str] = None
    zzi_status: Optional[str] = None
    planned_shipment_date: Optional[datetime] = None
    actual_shipment_date: Optional[datetime] = None
    safety_class: Optional[SafetyClass] = None
    qa_level: Optional[QARequirement] = None
    building_energy_block: Optional[str] = None
    kks_code: Optional[str] = None

class SectionResponse(SectionBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# ========== ШКАФ ==========
class CabinetBase(BaseModel):
    identifier: str = Field(..., max_length=50)
    section_id: int
    kks_code: Optional[str] = Field(None, max_length=12)
    cabinet_type: Optional[CabinetType] = None
    description: Optional[str] = None

class CabinetCreate(CabinetBase):
    pass

class CabinetUpdate(BaseModel):
    kks_code: Optional[str] = None
    cabinet_type: Optional[CabinetType] = None
    description: Optional[str] = None

class CabinetResponse(CabinetBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# ========== УЗЕЛ ==========
class NodeBase(BaseModel):
    identifier: str = Field(..., max_length=50)
    cabinet_id: int
    kks_code: Optional[str] = Field(None, max_length=15)
    node_type: Optional[NodeType] = None
    node_name: Optional[str] = None

class NodeCreate(NodeBase):
    pass

class NodeUpdate(BaseModel):
    kks_code: Optional[str] = None
    node_type: Optional[NodeType] = None
    node_name: Optional[str] = None

class NodeResponse(NodeBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# ========== КОМПОНЕНТ ==========
class ComponentBase(BaseModel):
    identifier: str = Field(..., max_length=50)
    node_id: int
    article_number: Optional[str] = Field(None, max_length=100)
    component_name: Optional[str] = None
    gost_tu: Optional[str] = Field(None, max_length=100)
    component_type: Optional[ComponentType] = None
    consumption_norm: Optional[str] = Field(None, max_length=50)
    unit_of_measure: Optional[str] = Field(None, max_length=20)

class ComponentCreate(ComponentBase):
    pass

class ComponentUpdate(BaseModel):
    article_number: Optional[str] = None
    component_name: Optional[str] = None
    gost_tu: Optional[str] = None
    component_type: Optional[ComponentType] = None
    consumption_norm: Optional[str] = None
    unit_of_measure: Optional[str] = None

class ComponentResponse(ComponentBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True