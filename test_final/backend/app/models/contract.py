# backend/app/models/contract.py
import enum
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class ZZIStatus(enum.Enum):
    """Статус ЗЗИ"""
    ПОЛУЧЕНО = "получено"
    НА_СОГЛАСОВАНИИ = "на согласовании"
    СОГЛАСОВАНО = "согласовано"
    ОТКЛОНЕНО = "отклонено"
    ТРЕБУЕТ_УТОЧНЕНИЯ = "требует уточнения"

class Contract(Base):
    __tablename__ = "contracts"
    
    id = Column(Integer, primary_key=True, index=True)
    contract_number = Column(String(100), unique=True, nullable=False, index=True)
    section_id = Column(Integer, ForeignKey('sections.id'), nullable=False, index=True)
    customer_name = Column(String(255))
    contract_date = Column(DateTime)
    contract_amount = Column(Integer)
    planned_shipment_date = Column(DateTime, index=True)
    
    section = relationship("Section", back_populates="contracts")
    zzi_records = relationship("ZZIRecord", back_populates="contract")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class ZZIRecord(Base):
    __tablename__ = "zzi_records"
    
    id = Column(Integer, primary_key=True, index=True)
    contract_id = Column(Integer, ForeignKey('contracts.id'), nullable=False, index=True)
    zzi_cipher = Column(String(100), index=True)
    zzi_status = Column(SQLEnum(ZZIStatus, native_enum=False))
    technical_requirements = Column(Text)
    submission_date = Column(DateTime)
    approval_date = Column(DateTime)
    iterations_count = Column(Integer, default=0)
    
    contract = relationship("Contract", back_populates="zzi_records")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)