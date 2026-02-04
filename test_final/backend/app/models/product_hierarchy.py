# backend/app/models/product_hierarchy.py
import enum
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Text, Enum as SQLEnum
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

# ========================================
# ПЕРЕЧИСЛЕНИЯ (наследуем от enum.Enum, НЕ от str!)
# ========================================

class SafetyClass(enum.Enum):
    """Класс безопасности"""
    CLASS_1 = "1"
    CLASS_2 = "2"
    CLASS_3 = "3"
    CLASS_4 = "4"

class QARequirement(enum.Enum):
    """Уровень требований по обеспечению качества"""
    LOW = "низкий"
    MEDIUM = "средний"
    HIGH = "высокий"
    CRITICAL = "критический"

class CabinetType(enum.Enum):
    """Тип шкафа"""
    ШКАФ_УПРАВЛЕНИЯ = "Шкаф управления"
    РАСПРЕДЕЛИТЕЛЬНЫЙ_ШКАФ = "Распределительный шкаф"
    ШКАФ_АВТОМАТИКИ = "Шкаф автоматики"
    ШКАФ_ПИТАНИЯ = "Шкаф питания"
    ШКАФ_СИГНАЛИЗАЦИИ = "Шкаф сигнализации"

class NodeType(enum.Enum):
    """Тип узла"""
    СИЛОВОЙ_УЗЕЛ = "Силовой узел"
    КОНТРОЛЬНЫЙ_УЗЕЛ = "Контрольный узел"
    КОММУТАЦИОННЫЙ_УЗЕЛ = "Коммутационный узел"
    ИНДИКАТОРНЫЙ_УЗЕЛ = "Индикаторный узел"
    ЗАЩИТНЫЙ_УЗЕЛ = "Защитный узел"

class ComponentType(enum.Enum):
    """Тип компонента"""
    ПКИ = "ПКИ"
    ДСЕ = "ДСЕ"

# ========================================
# МОДЕЛИ
# ========================================

class Section(Base):
    __tablename__ = "sections"
    
    id = Column(Integer, primary_key=True, index=True)
    identifier = Column(String(50), unique=True, nullable=False, index=True)
    contract_number = Column(String(100), index=True)
    zzi_cipher = Column(String(100), index=True)
    zzi_status = Column(String(50), index=True)
    planned_shipment_date = Column(DateTime, index=True)
    actual_shipment_date = Column(DateTime, index=True)
    safety_class = Column(SQLEnum(SafetyClass, native_enum=False))  # native_enum=False для хранения как строки
    qa_level = Column(SQLEnum(QARequirement, native_enum=False))
    building_energy_block = Column(String(200))
    kks_code = Column(String(9))
    
    # Отношения (ТОЛЬКО строковые ссылки!)
    cabinets = relationship("Cabinet", back_populates="section", cascade="all, delete-orphan")
    contracts = relationship("Contract", back_populates="section")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Cabinet(Base):
    __tablename__ = "cabinets"
    
    id = Column(Integer, primary_key=True, index=True)
    identifier = Column(String(50), unique=True, nullable=False, index=True)  # 🔑 ДОБАВЛЕНО ПОЛЕ
    section_id = Column(Integer, ForeignKey('sections.id'), nullable=False, index=True)
    kks_code = Column(String(12))
    cabinet_type = Column(SQLEnum(CabinetType, native_enum=False))
    description = Column(Text)
    
    # Отношения
    section = relationship("Section", back_populates="cabinets")
    nodes = relationship("Node", back_populates="cabinet", cascade="all, delete-orphan")
    production_stages = relationship("ProductionStage", back_populates="cabinet")
    quality_tests = relationship("QualityTest", back_populates="cabinet")
    shipping_records = relationship("ShippingRecord", back_populates="cabinet")
    # warehouse_records = relationship("WarehouseRecord", back_populates="cabinet")  # Временно закомментировано
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
class Node(Base):
    __tablename__ = "nodes"
    
    id = Column(Integer, primary_key=True, index=True)
    identifier = Column(String(50), unique=True, nullable=False, index=True)
    cabinet_id = Column(Integer, ForeignKey('cabinets.id'), nullable=False, index=True)
    kks_code = Column(String(15))
    node_type = Column(SQLEnum(NodeType, native_enum=False))
    node_name = Column(String(255))
    
    cabinet = relationship("Cabinet", back_populates="nodes")
    components = relationship("Component", back_populates="node", cascade="all, delete-orphan")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Component(Base):
    __tablename__ = "components"
    
    id = Column(Integer, primary_key=True, index=True)
    identifier = Column(String(50), unique=True, nullable=False, index=True)
    node_id = Column(Integer, ForeignKey('nodes.id'), nullable=False, index=True)
    article_number = Column(String(100), index=True)
    component_name = Column(String(255))
    gost_tu = Column(String(100))
    component_type = Column(SQLEnum(ComponentType, native_enum=False))
    consumption_norm = Column(String(50))
    unit_of_measure = Column(String(20))
    
    node = relationship("Node", back_populates="components")
    procurement_records = relationship("ProcurementRecord", back_populates="component")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)