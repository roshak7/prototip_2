# backend/scripts/full_generate.py
"""
Полная генерация данных для демонстрации полного цикла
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

clear_mappers()
Base.metadata.drop_all(bind=engine)
Base.metadata.clear()

from app.models.user import User, UserRole
from app.models.product_hierarchy import Section, Cabinet, Node, Component, SafetyClass, QARequirement, CabinetType, NodeType, ComponentType
from app.models.contract import Contract, ZZIRecord, ZZIStatus
from app.models.production_stage import ProductionStage, ProductionStageType
from app.models.quality_control import QualityTest, TestType, Defect, DefectSeverity
from app.models.procurement import ProcurementRecord, ProcurementStatus
from app.models.warehouse import WarehouseRecord
from app.models.shipping import ShippingRecord
from app.models.service import ServiceEvent, ServiceEventType
from app.models.monitoring import MonitoringIndicator, IndicatorValue, IndicatorCategory, IndicatorType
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
        ("sidorov", "sidorov@testik.ru", "Сидоров С.С.", UserRole.PROCUREMENT, "Отдел снабжения"),
        ("kuznetsov", "kuznetsov@testik.ru", "Кузнецов К.К.", UserRole.PRODUCTION_MASTER, "Цех сборки"),
        ("smirnov", "smirnov@testik.ru", "Смирнов С.С.", UserRole.QUALITY_ENGINEER, "ОТК"),
        ("popov", "popov@testik.ru", "Попов П.П.", UserRole.WAREHOUSE_KEEPER, "Склад"),
        ("vasiliev", "vasiliev@testik.ru", "Васильев В.В.", UserRole.SERVICE_ENGINEER, "Сервисная служба"),
        ("audit", "audit@testik.ru", "Аудитор А.А.", UserRole.AUDITOR, "Аудит"),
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
    print("✓ Пользователи созданы (9)")

def generate_sections(db: Session, count=10):
    db.execute(text("TRUNCATE TABLE sections RESTART IDENTITY CASCADE"))
    db.commit()
    
    safety_classes = list(SafetyClass)
    qa_levels = list(QARequirement)
    buildings = ["Энергоблок-1", "Энергоблок-2", "Энергоблок-3", "Здание А", "Здание Б", "Здание В"]
    
    sections = []
    for i in range(count):
        section = Section(
            identifier=f"SEC-{random_string(6)}",
            contract_number=f"ДОГ-{random.randint(1000, 9999)}/2024",
            zzi_cipher=f"ЗЗИ-{random.randint(10000, 99999)}",
            zzi_status=random.choice(["получено", "на согласовании", "согласовано"]),
            planned_shipment_date=datetime.now() + timedelta(days=random.randint(30, 180)),
            actual_shipment_date=None,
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
        for i in range(random.randint(2, 4)):
            cabinet = Cabinet(
                identifier=f"CAB-{random_string(6)}",
                section_id=section.id,
                kks_code=f"{section.kks_code}-{''.join(random.choices(string.ascii_uppercase, k=2))}{random.randint(10, 99)}",
                cabinet_type=random.choice(cabinet_types),
                description=f"Шкаф {random.choice(cabinet_types).value} для секции {section.identifier}"
            )
            db.add(cabinet)
            cabinets.append(cabinet)
    
    db.commit()
    print(f"✓ Шкафы созданы ({len(cabinets)})")
    return cabinets

def generate_nodes(db: Session, cabinets):
    db.execute(text("TRUNCATE TABLE nodes RESTART IDENTITY CASCADE"))
    db.commit()
    
    node_types = list(NodeType)
    nodes = []
    
    for cabinet in cabinets:
        for i in range(random.randint(3, 6)):
            node = Node(
                identifier=f"NODE-{random_string(6)}",
                cabinet_id=cabinet.id,
                kks_code=f"{cabinet.kks_code}-N{random.randint(1, 99)}",
                node_type=random.choice(node_types),
                node_name=f"{random.choice(node_types).value} №{i+1}"
            )
            db.add(node)
            nodes.append(node)
    
    db.commit()
    print(f"✓ Узлы созданы ({len(nodes)})")
    return nodes

def generate_components(db: Session, nodes):
    db.execute(text("TRUNCATE TABLE components RESTART IDENTITY CASCADE"))
    db.commit()
    
    component_types = list(ComponentType)
    components = []
    
    for node in nodes:
        for i in range(random.randint(5, 10)):
            comp_type = random.choice(component_types)
            component = Component(
                identifier=f"COMP-{random_string(6)}",
                node_id=node.id,
                article_number=f"ART-{random.randint(100000, 999999)}",
                component_name=f"Компонент {comp_type.value} №{i+1}",
                gost_tu=f"ГОСТ {random.randint(1000, 9999)}-{random.randint(2000, 2024)}",
                component_type=comp_type,
                consumption_norm=f"{random.randint(1, 10)} шт",
                unit_of_measure="шт"
            )
            db.add(component)
            components.append(component)
    
    db.commit()
    print(f"✓ Компоненты созданы ({len(components)})")
    return components

def generate_contracts(db: Session, sections):
    db.execute(text("TRUNCATE TABLE contracts RESTART IDENTITY CASCADE"))
    db.commit()
    
    contracts = []
    
    for section in sections:
        contract = Contract(
            contract_number=f"ДОГ-{random.randint(1000, 9999)}/2024",
            section_id=section.id,
            customer_name=f"ООО «{random.choice(['Энергосбыт', 'Теплосеть', 'Газпром', 'Росатом', 'Транснефть', 'Лукойл'])}»",
            contract_date=random_date(-365, -30),
            contract_amount=random.randint(500000, 15000000),
            planned_shipment_date=section.planned_shipment_date
        )
        db.add(contract)
        contracts.append(contract)
    
    db.commit()
    print(f"✓ Договоры созданы ({len(contracts)})")
    return contracts

def generate_zzi_records(db: Session, contracts):
    db.execute(text("TRUNCATE TABLE zzi_records RESTART IDENTITY CASCADE"))
    db.commit()
    
    zzi_records = []
    
    for contract in contracts:
        iterations = random.randint(1, 15)
        
        zzi = ZZIRecord(
            contract_id=contract.id,
            zzi_cipher=f"ЗЗИ-{random.randint(10000, 99999)}",
            zzi_status=random.choice([
                ZZIStatus.СОГЛАСОВАНО,
                ZZIStatus.СОГЛАСОВАНО,
                ZZIStatus.СОГЛАСОВАНО,
                ZZIStatus.НА_СОГЛАСОВАНИИ,
                ZZIStatus.ТРЕБУЕТ_УТОЧНЕНИЯ
            ]),
            technical_requirements=f"Технические требования для {contract.customer_name}",
            submission_date=random_date(-365, -60),
            approval_date=random_date(-60, 0) if random.random() > 0.3 else None,
            iterations_count=iterations
        )
        db.add(zzi)
        zzi_records.append(zzi)
    
    db.commit()
    print(f"✓ ЗЗИ записи созданы ({len(zzi_records)})")
    return zzi_records

def generate_production_stages(db: Session, cabinets):
    db.execute(text("TRUNCATE TABLE production_stages RESTART IDENTITY CASCADE"))
    db.commit()
    
    stage_types = list(ProductionStageType)
    production_stages = []
    
    for cabinet in cabinets:
        # Генерация 8-12 этапов для каждого шкафа
        for stage_type in random.sample(stage_types, random.randint(8, 12)):
            planned_start = datetime.now() + timedelta(days=random.randint(-60, 30))
            planned_end = planned_start + timedelta(days=random.randint(3, 15))
            
            if random.random() > 0.3:
                actual_start = planned_start + timedelta(days=random.randint(-2, 5))
                actual_end = actual_start + timedelta(days=random.randint(2, 20))
                is_completed = True
                is_delayed = (actual_end - planned_end).days > 3
            else:
                actual_start = None
                actual_end = None
                is_completed = False
                is_delayed = False
            
            stage = ProductionStage(
                cabinet_id=cabinet.id,
                stage_type=stage_type,
                stage_name=stage_type.value,
                planned_start_date=planned_start,
                planned_end_date=planned_end,
                actual_start_date=actual_start,
                actual_end_date=actual_end,
                is_planned=True,
                is_completed=is_completed,
                is_delayed=is_delayed,
                responsible_user_id=random.randint(1, 9),
                comments=f"Этап {stage_type.value} для шкафа {cabinet.identifier}"
            )
            db.add(stage)
            production_stages.append(stage)
    
    db.commit()
    print(f"✓ Производственные этапы созданы ({len(production_stages)})")
    return production_stages

def generate_quality_tests(db: Session, cabinets):
    db.execute(text("TRUNCATE TABLE quality_tests RESTART IDENTITY CASCADE"))
    db.execute(text("TRUNCATE TABLE defects RESTART IDENTITY CASCADE"))
    db.commit()
    
    test_types = list(TestType)
    quality_tests = []
    defects = []
    
    for cabinet in cabinets:
        for i in range(random.randint(2, 5)):
            test_type = random.choice(test_types)
            test_date = random_date(-90, 0)
            result = random.random() > 0.15  # 85% проходят успешно
            
            test = QualityTest(
                cabinet_id=cabinet.id,
                test_type=test_type,
                test_date=test_date,
                protocol_number=f"ПРТ-{random.randint(1000, 9999)}/2024",
                result=result,
                tester_user_id=random.randint(1, 9)
            )
            db.add(test)
            quality_tests.append(test)
            
            if not result:
                defect_count = random.randint(1, 3)
                for j in range(defect_count):
                    defect = Defect(
                        quality_test_id=test.id,
                        defect_description=f"Дефект №{j+1}: {random.choice(['Неправильная коммутация', 'Отсутствует заземление', 'Некорректная настройка реле', 'Повреждение изоляции'])}",
                        defect_severity=random.choice(list(DefectSeverity)),
                        detected_date=test_date,
                        responsible_user_id=random.randint(1, 9),
                        elimination_deadline=test_date + timedelta(days=random.randint(3, 10)),
                        elimination_date=test_date + timedelta(days=random.randint(5, 15)) if random.random() > 0.3 else None,
                        is_eliminated=random.random() > 0.3
                    )
                    db.add(defect)
                    defects.append(defect)
    
    db.commit()
    print(f"✓ Испытания качества созданы ({len(quality_tests)})")
    print(f"✓ Дефекты созданы ({len(defects)})")
    return quality_tests, defects

def generate_procurement(db: Session, components):
    db.execute(text("TRUNCATE TABLE procurement_records RESTART IDENTITY CASCADE"))
    db.commit()
    
    procurement_statuses = list(ProcurementStatus)
    suppliers = [
        "ООО «Электрокомплект»", "АО «Промэлектроника»", "ЗАО «Техноком»",
        "ООО «Релейные системы»", "ПАО «Кабельный завод»"
    ]
    
    procurement_records = []
    
    for component in components[:100]:  # Ограничиваем для скорости
        if random.random() > 0.5:
            order_date = random_date(-180, -30)
            planned_delivery = order_date + timedelta(days=random.randint(7, 60))
            
            if random.random() > 0.2:
                actual_delivery = planned_delivery + timedelta(days=random.randint(-3, 15))
                status = ProcurementStatus.ПОСТАВЛЕН
            else:
                actual_delivery = None
                status = random.choice([ProcurementStatus.В_РАБОТЕ, ProcurementStatus.ЗАКАЗАН])
            
            procurement = ProcurementRecord(
                component_id=component.id,
                procurement_type=component.component_type.value,
                procurement_status=status,
                order_date=order_date,
                planned_delivery_date=planned_delivery,
                actual_delivery_date=actual_delivery,
                supplier_name=random.choice(suppliers),
                quantity=random.randint(1, 50),
                unit_price=round(random.uniform(100, 50000), 2),
                is_defective=random.random() > 0.95
            )
            db.add(procurement)
            procurement_records.append(procurement)
    
    db.commit()
    print(f"✓ Закупки созданы ({len(procurement_records)})")
    return procurement_records

def generate_warehouse(db: Session, cabinets):
    db.execute(text("TRUNCATE TABLE warehouse_records RESTART IDENTITY CASCADE"))
    db.commit()
    
    warehouse_records = []
    
    for cabinet in cabinets[:30]:  # Ограничиваем для скорости
        if random.random() > 0.4:
            operation_date = random_date(-30, 0)
            
            warehouse = WarehouseRecord(
                cabinet_id=cabinet.id,
                operation_type="приёмка",
                operation_date=operation_date,
                location=f"Склад {random.randint(1, 5)}, ряд {random.randint(1, 10)}, место {random.randint(1, 20)}",
                packaging_status=random.random() > 0.3,
                documentation_complete=random.random() > 0.2
            )
            db.add(warehouse)
            warehouse_records.append(warehouse)
    
    db.commit()
    print(f"✓ Складские записи созданы ({len(warehouse_records)})")
    return warehouse_records

def generate_shipping(db: Session, cabinets):
    db.execute(text("TRUNCATE TABLE shipping_records RESTART IDENTITY CASCADE"))
    db.commit()
    
    shipping_records = []
    
    for cabinet in cabinets[:20]:  # Ограничиваем для скорости
        if random.random() > 0.7:
            shipping_date = random_date(-60, 0)
            
            shipping = ShippingRecord(
                cabinet_id=cabinet.id,
                shipping_date=shipping_date,
                shipping_document_number=f"ТОРГ-12-{random.randint(10000, 99999)}",
                transport_company=random.choice([
                    "ООО «Русская логистика»", "АО «Транс-Экспресс»", "ООО «Деловые перевозки»"
                ]),
                waybill_number=f"ТТН-{random.randint(100000, 999999)}",
                recipient=f"ООО «{random.choice(['Энергосбыт', 'Теплосеть', 'Газпром', 'Росатом'])}»"
            )
            db.add(shipping)
            shipping_records.append(shipping)
    
    db.commit()
    print(f"✓ Отгрузки созданы ({len(shipping_records)})")
    return shipping_records

def generate_service_events(db: Session, cabinets):
    db.execute(text("TRUNCATE TABLE service_events RESTART IDENTITY CASCADE"))
    db.commit()
    
    event_types = list(ServiceEventType)
    service_events = []
    
    for cabinet in cabinets[:10]:  # Ограничиваем для скорости
        if random.random() > 0.9:
            event_date = random_date(-180, 0)
            
            event = ServiceEvent(
                cabinet_id=cabinet.id,
                event_type=random.choice(event_types),
                event_date=event_date,
                description=f"Сервисное обслуживание: {random.choice(['Замена реле', 'Настройка параметров', 'Ремонт коммутации'])}",
                customer_request_date=event_date - timedelta(days=random.randint(1, 7)),
                response_date=event_date + timedelta(hours=random.randint(2, 48)),
                completion_date=event_date + timedelta(days=random.randint(1, 10)),
                specialist_user_id=random.randint(1, 9),
                result=f"Работы выполнены. {random.choice(['Оборудование работоспособно', 'Требуется замена компонентов'])}",
                customer_satisfaction=random.randint(7, 10)
            )
            db.add(event)
            service_events.append(event)
    
    db.commit()
    print(f"✓ Сервисные события созданы ({len(service_events)})")
    return service_events

def main():
    print("=" * 60)
    print("ПОЛНАЯ ГЕНЕРАЦИЯ ДАННЫХ ДЛЯ ДЕМОНСТРАЦИИ")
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
        contracts = generate_contracts(db, sections)
        zzi_records = generate_zzi_records(db, contracts)
        production_stages = generate_production_stages(db, cabinets)
        quality_tests, defects = generate_quality_tests(db, cabinets)
        procurement_records = generate_procurement(db, components)
        warehouse_records = generate_warehouse(db, cabinets)
        shipping_records = generate_shipping(db, cabinets)
        service_events = generate_service_events(db, cabinets)
        
        print("\n" + "=" * 60)
        print("✅ ПОЛНАЯ ГЕНЕРАЦИЯ УСПЕШНО ЗАВЕРШЕНА")
        print("=" * 60)
        print(f"\nСтатистика:")
        print(f"  • Пользователей: 9")
        print(f"  • Секций: {len(sections)}")
        print(f"  • Шкафов: {len(cabinets)}")
        print(f"  • Узлов: {len(nodes)}")
        print(f"  • Компонентов: {len(components)}")
        print(f"  • Договоров: {len(contracts)}")
        print(f"  • ЗЗИ: {len(zzi_records)}")
        print(f"  • Производственных этапов: {len(production_stages)}")
        print(f"  • Испытаний: {len(quality_tests)}")
        print(f"  • Дефектов: {len(defects)}")
        print(f"  • Закупок: {len(procurement_records)}")
        print(f"  • Складских записей: {len(warehouse_records)}")
        print(f"  • Отгрузок: {len(shipping_records)}")
        print(f"  • Сервисных событий: {len(service_events)}")
        
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()