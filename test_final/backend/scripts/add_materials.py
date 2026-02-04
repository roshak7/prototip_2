# backend/scripts/add_materials.py
import sys
import os
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
os.chdir(project_root)
sys.path.insert(0, str(project_root))

import random
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.product_hierarchy import Component, Node, Cabinet

def add_materials():
    db = SessionLocal()
    
    try:
        cabinets = db.query(Cabinet).all()
        if not cabinets:
            print("⚠️ Нет шкафов в базе данных")
            return
        
        materials_added = 0
        for cabinet in cabinets:
            nodes = db.query(Node).filter(Node.cabinet_id == cabinet.id).all()
            if not nodes:
                continue
            
            for node in nodes:
                for i in range(random.randint(2, 3)):
                    material_variants = [
                        ('Провод', 'м', '5м', '10м'),
                        ('Смазка', 'л', '0.5л', '1л'),
                        ('Лента', 'шт', '1шт', '5шт'),
                        ('Клеммы', 'шт', '10шт', '50шт'),
                        ('Термо', 'м', '2м', '5м'),
                        ('Маркер', 'шт', '100шт'),
                        ('Крепеж', 'шт', '50шт'),
                        ('Предохр', 'шт', '5шт'),
                        ('Стяжки', 'шт', '100шт')
                    ]
                    
                    material = random.choice(material_variants)
                    quantity = random.choice(material[2:])
                    unit = material[1][:3]
                    
                    cabinet_id = cabinet.identifier.replace('CAB-', '')[:8]
                    node_id = node.identifier.replace('NODE-', '')[:8]
                    mat_id = f"MAT-{cabinet_id}-{node_id}-{i+1:02d}"[:50]
                    
                    component = Component(
                        identifier=mat_id,
                        node_id=node.id,
                        article_number=f"MAT-{random.randint(1000, 9999)}",
                        component_name=f"{material[0]} {quantity}",
                        gost_tu=f"ТУ{random.randint(1000,9999)}",
                        component_type="Материалы",
                        consumption_norm=f"{random.randint(1,5)}{unit}"[:10],
                        unit_of_measure=unit
                    )
                    db.add(component)
                    materials_added += 1
        
        db.commit()
        print(f"✅ Добавлено {materials_added} материалов к {len(cabinets)} шкафам")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    add_materials()