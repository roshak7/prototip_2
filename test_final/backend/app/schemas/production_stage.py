# backend/app/schemas/production_stage.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class ProductionStageType(str, Enum):
    """Тип производственного этапа"""
    ОБРАБОТКА_ЗЗИ = "обработка_ззи"
    НАПРАВЛЕНИЕ_ЗАПРОСА_СОГЛАСОВАНИЯ = "направление_запроса_согласования"
    СОГЛАСОВАНИЕ_ВЕРСИИ_ЗЗИ = "согласование_версии_ззи"
    РАЗРАБОТКА_КД_СУБПОДРЯДЧИКИ = "разработка_кд_субподрядчики"
    РАЗРАБОТКА_КД_ПН = "разработка_кд_пн"
    СОГЛАСОВАНИЕ_ПК = "согласование_пк"
    СОГЛАСОВАНИЕ_ПН = "согласование_пн"
    ОФОРМЛЕНИЕ_ЗАЯВКИ_ЗАКУПКА = "оформление_заявки_закупка"
    ОФОРМЛЕНИЕ_ЗАДАНИЯ_ИЗГОТОВЛЕНИЕ = "оформление_задания_изготовление"
    ЗАКУПКА_ПКИ = "закупка_пки"
    ИЗГОТОВЛЕНИЕ_ДСЕ = "изготовление_дсе"
    ОТБОРКА = "отборка"
    ЗАПУСК_УЗЛОВ = "запуск_узлов"
    СБОРКА_УЗЛОВ = "сборка_узлов"
    СБОРКА_ШКАФА = "сборка_шкафа"
    ПОДГОТОВКА_ДОКУМЕНТАЦИИ = "подготовка_документации"
    ПЕРВИЧНЫЙ_КОНТРОЛЬНЫЙ_ТЕСТ = "первичный_контрольный_тест"
    ОТК = "отк"
    ПРИЕМОСДАТОЧНЫЕ_ИСПЫТАНИЯ = "приемосдаточные_испытания"
    ПРОМЕЖУТОЧНЫЕ_ИСПЫТАНИЯ = "промежуточные_испытания"
    УПАКОВЫВАНИЕ = "упаковывание"
    ОТГРУЗКА = "отгрузка"

class ProductionStageBase(BaseModel):
    cabinet_id: int
    stage_type: ProductionStageType
    stage_name: Optional[str] = None
    planned_start_date: Optional[datetime] = None
    planned_end_date: Optional[datetime] = None
    actual_start_date: Optional[datetime] = None
    actual_end_date: Optional[datetime] = None
    is_planned: bool = True
    is_completed: bool = False
    is_delayed: bool = False
    responsible_user_id: Optional[int] = None
    comments: Optional[str] = None

class ProductionStageCreate(ProductionStageBase):
    pass

class ProductionStageUpdate(BaseModel):
    stage_name: Optional[str] = None
    planned_start_date: Optional[datetime] = None
    planned_end_date: Optional[datetime] = None
    actual_start_date: Optional[datetime] = None
    actual_end_date: Optional[datetime] = None
    is_planned: Optional[bool] = None
    is_completed: Optional[bool] = None
    is_delayed: Optional[bool] = None
    responsible_user_id: Optional[int] = None
    comments: Optional[str] = None

class ProductionStageResponse(ProductionStageBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True