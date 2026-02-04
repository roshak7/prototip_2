# backend/app/models/service.py
import enum
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Text, Enum as SQLEnum, Float
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base 
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum as SQLEnum, Text  # Исправлено: просто Text

class ServiceEventType(str, enum.Enum):
    """Тип сервисного события"""
    ГАРАНТИЙНЫЙ_РЕМОНТ = "гарантийный_ремонт"
    ПЛАНОВОЕ_ТО = "плановое_ТО"
    ПОСТГАРАНТИЙНЫЙ_РЕМОНТ = "постгарантийный_ремонт"
    КОНСУЛЬТАЦИЯ = "консультация"
    УТИЛИЗАЦИЯ = "утилизация"

class ServiceEvent(Base):
    __tablename__ = "service_events"
    
    id = Column(Integer, primary_key=True, index=True)
    cabinet_id = Column(Integer, ForeignKey('cabinets.id'), nullable=False, index=True)
    event_type = Column(SQLEnum(ServiceEventType), index=True)
    event_date = Column(DateTime, default=datetime.utcnow)
    description = Column(Text)
    customer_request_date = Column(DateTime)
    response_date = Column(DateTime)
    completion_date = Column(DateTime)
    specialist_user_id = Column(Integer, ForeignKey('users.id'))
    result = Column(Text)
    customer_satisfaction = Column(Integer)
    
    # Связи
    specialist = relationship("User")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)