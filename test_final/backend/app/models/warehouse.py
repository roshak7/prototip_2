# backend/app/models/warehouse.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base  # ЕДИНСТВЕННЫЙ импорт Base

class WarehouseRecord(Base):
    __tablename__ = "warehouse_records"
    
    id = Column(Integer, primary_key=True, index=True)
    cabinet_id = Column(Integer, ForeignKey('cabinets.id'), nullable=False, index=True)
    operation_type = Column(String(50))
    operation_date = Column(DateTime, default=datetime.utcnow)
    location = Column(String(255))
    packaging_status = Column(Boolean, default=False)
    documentation_complete = Column(Boolean, default=False)
    
    # Отношения (строковая ссылка!)
    cabinet = relationship("Cabinet", back_populates="warehouse_records")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)