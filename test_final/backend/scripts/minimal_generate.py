# backend/scripts/minimal_generate.py
"""
Минимальная генерация данных (только базовые сущности)
"""
import sys
import os
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
os.chdir(project_root)
sys.path.insert(0, str(project_root))

import random
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine, Base

# Очистка и создание таблиц
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

from app.models.user import User, UserRole
from app.models.product_hierarchy import Section, Cabinet
from app.core.security import get_password_hash

def random_date(start_days=-365, end_days=0):
    start = datetime.now() + timedelta(days=start_days)
    end = datetime.now() + timedelta(days=end_days)
    return start + timedelta(seconds=random.randint(0, int((end - start).total_seconds())))

db = SessionLocal()

# Создание пользователей
users = [
    ("admin", "admin@testik.ru", "Администратор", UserRole.SUPERVISOR, "Администрация"),
    ("ivanov", "ivanov@testik.ru", "Иванов И.И.", UserRole.SALES_MANAGER, "Отдел продаж"),
]
for username, email, full_name, role, department in users:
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
print("✓ Пользователи созданы")

# Создание секций
for i in range(5):
    section = Section(
        identifier=f"SEC-{i:03d}",
        contract_number=f"ДОГ-{random.randint(1000,9999)}/2024",
        zzi_cipher=f"ЗЗИ-{random.randint(10000,99999)}",
        zzi_status="согласовано",
        planned_shipment_date=datetime.now() + timedelta(days=random.randint(30, 180)),
        safety_class="1",
        qa_level="средний",
        building_energy_block="Энергоблок-1",
        kks_code=f"ABC{random.randint(100,999)}X"
    )
    db.add(section)
db.commit()
print("✓ Секции созданы (5)")

# Создание шкафов
sections = db.query(Section).all()
for section in sections:
    for i in range(2):
        cabinet = Cabinet(
            identifier=f"CAB-{section.identifier}-{i}",
            section_id=section.id,
            kks_code=f"{section.kks_code}-SKF{i}",
            cabinet_type="Шкаф управления",
            description=f"Тестовый шкаф {i} для секции {section.identifier}"
        )
        db.add(cabinet)
db.commit()
print("✓ Шкафы созданы (10)")

db.close()
print("\n✅ МИНИМАЛЬНАЯ ГЕНЕРАЦИЯ ЗАВЕРШЕНА")