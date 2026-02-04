# backend/app/models/quality_control.py
import enum
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Text, Enum as SQLEnum, Float
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base 
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum as SQLEnum, Text  # Исправлено: просто Text

class TestType(str, enum.Enum):
    """Тип испытания"""
    ПЕРВИЧНЫЙ_КОНТРОЛЬНЫЙ_ТЕСТ = "1КТ"
    ОТК = "ОТК"
    ПРИЕМОСДАТОЧНЫЕ_ИСПЫТАНИЯ = "ПСИ"
    ПРОМЕЖУТОЧНЫЕ_ИСПЫТАНИЯ = "ПИ"

class DefectSeverity(str, enum.Enum):
    """Критичность дефекта"""
    КРИТИЧЕСКИЙ = "критический"
    СУЩЕСТВЕННЫЙ = "существенный"
    НЕЗНАЧИТЕЛЬНЫЙ = "незначительный"

class QualityTest(Base):
    __tablename__ = "quality_tests"
    
    id = Column(Integer, primary_key=True, index=True)
    cabinet_id = Column(Integer, ForeignKey('cabinets.id'), nullable=False, index=True)
    test_type = Column(SQLEnum(TestType), index=True)
    test_date = Column(DateTime)
    protocol_number = Column(String(100))               # Номер протокола
    result = Column(Boolean)                            # Результат (прошёл/не прошёл)
    tester_user_id = Column(Integer, ForeignKey('users.id'))  # Провёл испытание
    
    # Связи
    cabinet = relationship("Cabinet", back_populates="quality_tests")
    tester = relationship("User")
    defects = relationship("Defect", back_populates="quality_test")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Defect(Base):
    __tablename__ = "defects"
    
    id = Column(Integer, primary_key=True, index=True)
    quality_test_id = Column(Integer, ForeignKey('quality_tests.id'), nullable=False, index=True)
    defect_description = Column(Text)                   # Описание дефекта
    defect_severity = Column(SQLEnum(DefectSeverity), index=True)  # Критичность
    detected_date = Column(DateTime, default=datetime.utcnow)
    responsible_user_id = Column(Integer, ForeignKey('users.id'))  # Ответственный за устранение
    elimination_deadline = Column(DateTime)             # Срок устранения
    elimination_date = Column(DateTime)                 # Фактическая дата устранения
    is_eliminated = Column(Boolean, default=False)      # Устранён
    
    # Связи
    quality_test = relationship("QualityTest", back_populates="defects")
    responsible_user = relationship("User")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)