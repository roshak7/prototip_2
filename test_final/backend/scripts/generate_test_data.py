# backend/scripts/generate_test_data.py
"""
Финальная версия генерации тестовых данных
"""
import sys
import os
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
os.chdir(project_root)
sys.path.insert(0, str(project_root))

import random
import string
from datetime import datetime, timedelta
from sqlalchemy.orm import Session, clear_mappers
from sqlalchemy import text
from app.core.database import SessionLocal, engine, Base

# 🔑 ПОЛНАЯ ОЧИСТКА
clear_mappers()
Base.metadata.drop_all(bind=engine)
Base.metadata.clear()

# Импорт моделей
from app.models.user import User, UserRole
from app.models.product_hierarchy import Section, Cabinet, Node, Component, SafetyClass, QARequirement, CabinetType, NodeType, ComponentType
from app.models.contract import Contract, ZZIRecord, ZZIStatus
from app.core.security import get_password_hash

def random_string(length=10):
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))

def random_date(start_days=-365, end_days=0):
    start = datetime.now() + timedelta(days=start_days)
    end = datetime.now() + timedelta(days=end_days)
    return start + timedelta(seconds=random.randint(0, int((end - start).total_seconds())))

def generate_users(db: Session):
    db.execute(text("TRUNCATE TABLE users RESTART IDENTITY CASCADE"))
    db.commit()
    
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
    print("✓ Пользователи созданы (3)")

def generate_sections(db: Session, count=5):
    db.execute(text("TRUNCATE TABLE sections RESTART IDENTITY CASCADE"))
    db.commit()
    
    safety_classes = list(SafetyClass)
    qa_levels = list(QARequirement)
    buildings = ["Энергоблок-1", "Энергоблок-2"]
    
    sections = []
    for i in range(count):
        section = Section(
            identifier=f"SEC-{random_string(6)}",
            contract_number=f"ДОГ-{random.randint(1000, 9999)}/2024",
            zzi_cipher=f"ЗЗИ-{random.randint(10000, 99999)}",
            zzi_status="согласовано",
            planned_shipment_date=datetime.now() + timedelta(days=random.randint(30, 180)),
            safety_class=random.choice(safety_classes),
            qa_level=random.choice(qa_levels),
            building_energy_block=random.choice(buildings),
            kks_code=f"{''.join(random.choices(string.ascii_uppercase, k=3))}{random.randint(100, 999)}{random.choice(string.ascii_uppercase)}"
        )
        db.add(section)
        sections.append(section)
    
    db.commit()
    print(f"✓ Секции созданы ({len(sections)})")
    return sections

def generate_cabinets(db: Session, sections):
    db.execute(text("TRUNCATE TABLE cabinets RESTART IDENTITY CASCADE"))
    db.commit()
    
    cabinet_types = list(CabinetType)
    cabinets = []
    
    for section in sections:
        for i in range(2):
            cabinet = Cabinet(
                identifier=f"CAB-{random_string(6)}",  # 🔑 Теперь поле существует
                section_id=section.id,
                kks_code=f"{section.kks_code}-{''.join(random.choices(string.ascii_uppercase, k=2))}{random.randint(10, 99)}",
                cabinet_type=random.choice(cabinet_types),
                description=f"Шкаф {random.choice(cabinet_types).value}"
            )
            db.add(cabinet)
            cabinets.append(cabinet)
    
    db.commit()
    print(f"✓ Шкафы созданы ({len(cabinets)})")
    return cabinets

def main():
    print("=" * 60)
    print("ГЕНЕРАЦИЯ ТЕСТОВЫХ ДАННЫХ")
    print("=" * 60)
    
    # Создание таблиц
    Base.metadata.create_all(bind=engine)
    print("✓ Таблицы созданы")
    
    db = SessionLocal()
    
    try:
        generate_users(db)
        sections = generate_sections(db, count=5)
        cabinets = generate_cabinets(db, sections)
        
        print("\n" + "=" * 60)
        print("✅ ГЕНЕРАЦИЯ УСПЕШНО ЗАВЕРШЕНА")
        print("=" * 60)
        print(f"\nСтатистика:")
        print(f"  • Пользователей: 3")
        print(f"  • Секций: {len(sections)}")
        print(f"  • Шкафов: {len(cabinets)}")
        
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()