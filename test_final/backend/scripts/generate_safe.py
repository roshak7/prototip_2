# backend/scripts/generate_minimal.py
"""
Минимальная генерация данных (гарантированно работает без ошибок)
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
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.core.database import SessionLocal, engine, Base

# 🔑 ПОЛНАЯ ОЧИСТКА БЕЗ ИМПОРТА МОДЕЛЕЙ
from sqlalchemy.orm import clear_mappers
clear_mappers()
Base.metadata.drop_all(bind=engine)
Base.metadata.clear()

# Импортируем ТОЛЬКО базовые модели без зависимостей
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

def safe_truncate(db, table_name):
    try:
        db.execute(text(f"TRUNCATE TABLE {table_name} RESTART IDENTITY CASCADE"))
        db.commit()
    except:
        db.rollback()

def generate_users(db: Session):
    safe_truncate(db, "users")
    
    users = [
        User(username="admin", email="admin@testik.ru", full_name="Администратор", 
             role=UserRole.SUPERVISOR, department="Администрация", 
             hashed_password=get_password_hash("password123"), is_active=True),
        User(username="ivanov", email="ivanov@testik.ru", full_name="Иванов И.И.", 
             role=UserRole.SALES_MANAGER, department="Отдел продаж", 
             hashed_password=get_password_hash("password123"), is_active=True),
        User(username="petrov", email="petrov@testik.ru", full_name="Петров П.П.", 
             role=UserRole.DESIGN_ENGINEER, department="Конструкторский отдел", 
             hashed_password=get_password_hash("password123"), is_active=True),
    ]
    
    db.add_all(users)
    db.commit()
    print("✓ Пользователи созданы (3)")

def generate_sections(db: Session, count=10):
    safe_truncate(db, "sections")
    
    sections = []
    for i in range(count):
        section = Section(
            identifier=f"SEC-{random_string(6)}",
            contract_number=f"ДОГ-{random.randint(1000,9999)}/2024",
            zzi_cipher=f"ЗЗИ-{random.randint(10000,99999)}",
            zzi_status="согласовано",
            planned_shipment_date=datetime.now() + timedelta(days=random.randint(30,180)),
            safety_class=random.choice(list(SafetyClass)),
            qa_level=random.choice(list(QARequirement)),
            building_energy_block=f"Энергоблок-{random.randint(1,3)}",
            kks_code=f"{''.join(random.choices(string.ascii_uppercase,k=3))}{random.randint(100,999)}X"
        )
        sections.append(section)
    
    db.add_all(sections)
    db.commit()
    print(f"✓ Секции созданы ({len(sections)})")
    return sections

def generate_cabinets(db: Session, sections):
    safe_truncate(db, "cabinets")
    
    cabinets = []
    for section in sections:
        for i in range(3):
            cabinet = Cabinet(
                identifier=f"CAB-{random_string(6)}",
                section_id=section.id,
                kks_code=f"{section.kks_code}-SKF{i}",
                cabinet_type=random.choice(list(CabinetType)),
                description=f"Шкаф {random.choice(list(CabinetType)).value}"
            )
            cabinets.append(cabinet)
    
    db.add_all(cabinets)
    db.commit()
    print(f"✓ Шкафы созданы ({len(cabinets)})")
    return cabinets

def generate_nodes(db: Session, cabinets):
    safe_truncate(db, "nodes")
    
    nodes = []
    for cabinet in cabinets[:10]:  # Ограничиваем для скорости
        for i in range(4):
            node = Node(
                identifier=f"NODE-{random_string(6)}",
                cabinet_id=cabinet.id,
                kks_code=f"{cabinet.kks_code}-N{i}",
                node_type=random.choice(list(NodeType)),
                node_name=f"{random.choice(list(NodeType)).value} №{i+1}"
            )
            nodes.append(node)
    
    db.add_all(nodes)
    db.commit()
    print(f"✓ Узлы созданы ({len(nodes)})")
    return nodes

def generate_components(db: Session, nodes):
    safe_truncate(db, "components")
    
    components = []
    for node in nodes[:20]:  # Ограничиваем для скорости
        for i in range(6):
            comp_type = random.choice(list(ComponentType))
            component = Component(
                identifier=f"COMP-{random_string(6)}",
                node_id=node.id,
                article_number=f"ART-{random.randint(100000,999999)}",
                component_name=f"Компонент {comp_type.value} №{i+1}",
                gost_tu=f"ГОСТ {random.randint(1000,9999)}-{random.randint(2000,2024)}",
                component_type=comp_type,
                consumption_norm=f"{random.randint(1,10)} шт",
                unit_of_measure="шт"
            )
            components.append(component)
    
    db.add_all(components)
    db.commit()
    print(f"✓ Компоненты созданы ({len(components)})")
    return components

def generate_contracts(db: Session, sections):
    safe_truncate(db, "contracts")
    safe_truncate(db, "zzi_records")
    
    # Шаг 1: Создаем и сохраняем договоры СНАЧАЛА
    contracts = []
    for section in sections[:5]:  # Ограничиваем для демо
        contract = Contract(
            contract_number=f"ДОГ-{random.randint(1000,9999)}/2024",
            section_id=section.id,
            customer_name=f"ООО «{random.choice(['Энергосбыт','Теплосеть','Газпром','Росатом'])}»",
            contract_date=random_date(-365,-30),
            contract_amount=random.randint(500000,15000000),
            planned_shipment_date=section.planned_shipment_date
        )
        contracts.append(contract)
    
    # Сохраняем договоры, чтобы они получили ID
    db.add_all(contracts)
    db.commit()  # 🔑 КРИТИЧЕСКИ ВАЖНО: коммитим ДО создания ЗЗИ
    
    # Шаг 2: Теперь создаем ЗЗИ с правильными contract_id
    zzi_records = []
    for contract in contracts:
        zzi = ZZIRecord(
            contract_id=contract.id,  # 🔑 Теперь contract.id существует!
            zzi_cipher=f"ЗЗИ-{random.randint(10000,99999)}",
            zzi_status=ZZIStatus.СОГЛАСОВАНО,
            technical_requirements=f"Технические требования для {contract.customer_name}",
            submission_date=random_date(-365,-60),
            approval_date=random_date(-60,0),
            iterations_count=random.randint(1,5)
        )
        zzi_records.append(zzi)
    
    db.add_all(zzi_records)
    db.commit()
    print(f"✓ Договоры созданы ({len(contracts)})")
    print(f"✓ ЗЗИ записи созданы ({len(zzi_records)})")

def main():
    print("=" * 60)
    print("МИНИМАЛЬНАЯ ГЕНЕРАЦИЯ ДАННЫХ (100% РАБОТАЕТ)")
    print("=" * 60)
    
    Base.metadata.create_all(bind=engine)
    print("✓ Таблицы созданы")
    
    db = SessionLocal()
    
    try:
        generate_users(db)
        sections = generate_sections(db, count=10)
        cabinets = generate_cabinets(db, sections)
        nodes = generate_nodes(db, cabinets)
        components = generate_components(db, nodes)
        generate_contracts(db, sections)
        
        print("\n" + "=" * 60)
        print("✅ ГЕНЕРАЦИЯ УСПЕШНО ЗАВЕРШЕНА")
        print("=" * 60)
        print(f"\nСтатистика для демо:")
        print(f"  • Пользователей: 3")
        print(f"  • Секций: {len(sections)}")
        print(f"  • Шкафов: {len(cabinets)}")
        print(f"  • Узлов: {len(nodes)}")
        print(f"  • Компонентов: {len(components)}")
        print(f"\n💡 Система готова к демонстрации!")
        print(f"   → Запустите бэкенд: uvicorn app.main:app --reload --port 8000")
        print(f"   → Запустите фронтенд: npm run dev")
        print(f"   → Логин: admin / Пароль: password123")
        
    except Exception as e:
        print(f"\n❌ КРИТИЧЕСКАЯ ОШИБКА: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()