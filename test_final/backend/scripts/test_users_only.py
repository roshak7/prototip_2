# backend/test_users_only.py
"""
Ультра-минимальная генерация: только пользователи с очисткой таблицы
"""
import sys
import os
from pathlib import Path

project_root = Path(__file__).resolve().parent
os.chdir(project_root)
sys.path.insert(0, str(project_root))

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum as SQLEnum, text
from sqlalchemy.orm import declarative_base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import enum
from passlib.context import CryptContext

# Создаём ОТДЕЛЬНЫЙ Base только для теста
Base = declarative_base()

class UserRole(str, enum.Enum):
    SUPERVISOR = "supervisor"
    SALES_MANAGER = "sales_manager"
    DESIGN_ENGINEER = "design_engineer"
    PROCUREMENT = "procurement"
    PRODUCTION_MASTER = "production_master"
    QUALITY_ENGINEER = "quality_engineer"
    WAREHOUSE_KEEPER = "warehouse_keeper"
    SERVICE_ENGINEER = "service_engineer"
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

# Настройка подключения
engine = create_engine(
    "postgresql://postgres:1@localhost:5432/monitoring_db",
    connect_args={"client_encoding": "utf8"}
)

# Очистка и создание таблицы
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

# Хеширование пароля
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

# Генерация пользователей
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db = SessionLocal()

users_data = [
    ("admin", "admin@testik.ru", "Администратор", UserRole.SUPERVISOR, "Администрация"),
    ("ivanov", "ivanov@testik.ru", "Иванов И.И.", UserRole.SALES_MANAGER, "Отдел продаж"),
    ("petrov", "petrov@testik.ru", "Петров П.П.", UserRole.DESIGN_ENGINEER, "Конструкторский отдел"),
]

for username, email, full_name, role, department in users_data:
    user = User(
        username=username,
        email=email,
        full_name=full_name,
        role=role,
        department=department,
        hashed_password=get_password_hash("password123"),
        is_active=True
    )
    db.add(user)

db.commit()
db.close()

print("✅ Пользователи успешно созданы!")
print("\nТестовые учётные данные:")
for username, _, full_name, _, _ in users_data:
    print(f"  • {full_name}: {username} / password123")