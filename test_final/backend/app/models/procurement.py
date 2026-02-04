# backend/app/models/procurement.py
import enum
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Text, Enum as SQLEnum, Float
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base 
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum as SQLEnum, Text  # Исправлено: просто Text
class ProcurementStatus(str, enum.Enum):
    """Статус закупки"""
    ЗАЯВКА_ОФОРМЛЕНА = "заявка_оформлена"
    В_РАБОТЕ = "в_работе"
    ЗАКАЗАН = "заказан"
    ПОСТАВЛЕН = "поставлен"
    ПРОСРОЧЕН = "просрочен"

class ProcurementRecord(Base):
    __tablename__ = "procurement_records"
    
    id = Column(Integer, primary_key=True, index=True)
    component_id = Column(Integer, ForeignKey('components.id'), nullable=False, index=True)
    procurement_type = Column(String(50))               # Тип закупки (ПКИ/ДСЕ)
    procurement_status = Column(SQLEnum(ProcurementStatus), index=True)
    order_date = Column(DateTime)                       # Дата заказа
    planned_delivery_date = Column(DateTime)            # Плановая дата поставки
    actual_delivery_date = Column(DateTime)             # Фактическая дата поставки
    supplier_name = Column(String(255))                 # Наименование поставщика
    quantity = Column(Integer)                          # Количество
    unit_price = Column(Float)                          # Цена за единицу
    is_defective = Column(Boolean, default=False)       # Дефектный при входном контроле
    
    # Связи
    component = relationship("Component", back_populates="procurement_records")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class WarehouseRecord(Base):
    __tablename__ = "warehouse_records"
    
    id = Column(Integer, primary_key=True, index=True)
    cabinet_id = Column(Integer, ForeignKey('cabinets.id'), nullable=False, index=True)
    operation_type = Column(String(50))                 # Тип операции (приёмка, отгрузка)
    operation_date = Column(DateTime, default=datetime.utcnow)
    location = Column(String(255))                      # Место хранения
    packaging_status = Column(Boolean, default=False)   # Упакован
    documentation_complete = Column(Boolean, default=False)  # Документация комплектна
    
    # Связи
    cabinet = relationship("Cabinet")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)