# backend/app/models/production_stage.py
import enum
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Text, Enum as SQLEnum
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class ProductionStageType(enum.Enum):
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

class ProductionStage(Base):
    __tablename__ = "production_stages"
    
    id = Column(Integer, primary_key=True, index=True)
    cabinet_id = Column(Integer, ForeignKey('cabinets.id'), nullable=False, index=True)
    stage_type = Column(SQLEnum(ProductionStageType, native_enum=False))
    stage_name = Column(String(255))
    planned_start_date = Column(DateTime)
    planned_end_date = Column(DateTime)
    actual_start_date = Column(DateTime)
    actual_end_date = Column(DateTime)
    is_planned = Column(Boolean, default=True)
    is_completed = Column(Boolean, default=False)
    is_delayed = Column(Boolean, default=False)
    responsible_user_id = Column(Integer, ForeignKey('users.id'))
    comments = Column(Text)
    
    cabinet = relationship("Cabinet", back_populates="production_stages")
    responsible_user = relationship("User")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)