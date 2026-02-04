# backend/app/models/user.py
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum as SQLEnum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base

class UserRole(str, enum.Enum):
    SALES_MANAGER = "sales_manager"
    DESIGN_ENGINEER = "design_engineer"
    PROCUREMENT = "procurement"
    PRODUCTION_MASTER = "production_master"
    QUALITY_ENGINEER = "quality_engineer"
    WAREHOUSE_KEEPER = "warehouse_keeper"
    SERVICE_ENGINEER = "service_engineer"
    SUPERVISOR = "supervisor"
    AUDITOR = "auditor"

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255))
    role = Column(SQLEnum(UserRole), nullable=False, index=True)
    department = Column(String(100))
    is_active = Column(Boolean, default=True)
    last_login = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Отношения (строковые ссылки!)
    audit_logs = relationship("AuditLog", back_populates="user", cascade="all, delete-orphan")