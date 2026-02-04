# backend/app/models/monitoring.py
import enum
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, Boolean, Text, Enum as SQLEnum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base 
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum as SQLEnum, Text  # Исправлено: просто Text

class IndicatorCategory(str, enum.Enum):
    """Категория показателя"""
    ВРЕМЯ = "время"
    КАЧЕСТВО = "качество"
    СТОИМОСТЬ = "стоимость"
    НАДЕЖНОСТЬ = "надёжность"

class IndicatorType(str, enum.Enum):
    """Тип показателя"""
    БАЗОВЫЙ = "базовый"
    ДОПОЛНИТЕЛЬНЫЙ = "дополнительный"

class MonitoringIndicator(Base):
    __tablename__ = "monitoring_indicators"
    
    id = Column(Integer, primary_key=True, index=True)
    indicator_code = Column(String(100), unique=True, nullable=False, index=True)  # Код показателя
    indicator_name = Column(String(255), nullable=False)  # Наименование показателя
    unit_of_measure = Column(String(50))                  # Единица измерения
    indicator_type = Column(SQLEnum(IndicatorType))       # Тип показателя
    lifecycle_stage = Column(Integer, index=True)         # Этап ЖЦ (1-7)
    category = Column(SQLEnum(IndicatorCategory))         # Категория
    target_value = Column(Float)                          # Целевое значение
    warning_threshold = Column(Float)                     # Порог предупреждения
    critical_threshold = Column(Float)                    # Критический порог
    description = Column(Text)                            # Описание
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class IndicatorValue(Base):
    __tablename__ = "indicator_values"
    
    id = Column(Integer, primary_key=True, index=True)
    indicator_id = Column(Integer, ForeignKey('monitoring_indicators.id'), nullable=False, index=True)
    cabinet_id = Column(Integer, ForeignKey('cabinets.id'), nullable=False, index=True)
    measurement_date = Column(DateTime, default=datetime.utcnow, index=True)
    actual_value = Column(Float, nullable=False)
    status = Column(String(50), index=True)               # 'в_норме', 'предупреждение', 'критично'
    comments = Column(Text)
    
    # Связи
    indicator = relationship("MonitoringIndicator")
    cabinet = relationship("Cabinet")
    
    created_at = Column(DateTime, default=datetime.utcnow)