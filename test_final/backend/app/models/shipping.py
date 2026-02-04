# backend/app/models/shipping.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base 
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum as SQLEnum, Text  # Исправлено: просто Text
class ShippingRecord(Base):
    __tablename__ = "shipping_records"
    
    id = Column(Integer, primary_key=True, index=True)
    cabinet_id = Column(Integer, ForeignKey('cabinets.id'), nullable=False, index=True)
    shipping_date = Column(DateTime, index=True)        # Дата отгрузки
    shipping_document_number = Column(String(100))       # Номер отгрузочного документа
    transport_company = Column(String(255))             # Транспортная компания
    waybill_number = Column(String(100))                # Номер транспортной накладной
    recipient = Column(String(255))                     # Получатель
    comments = Column(Text)
    
    # Связи
    cabinet = relationship("Cabinet", back_populates="shipping_records")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)