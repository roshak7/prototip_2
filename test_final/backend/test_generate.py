# backend/test_generate.py
"""
Тест генерации данных с единым Base
"""
import sys
import os
from pathlib import Path

project_root = Path(__file__).resolve().parent
os.chdir(project_root)
sys.path.insert(0, str(project_root))

from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine, Base
from app.models.user import User, UserRole
from app.core.security import get_password_hash

def generate_test_user(db: Session):
    user = User(
        username="admin",
        email="admin@testik.ru",
        full_name="Администратор",
        role=UserRole.SUPERVISOR,
        department="Администрация",
        hashed_password=get_password_hash("password123"),
        is_active=True
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    print(f"✓ Пользователь создан с ID: {user.id}")
    return user

def main():
    print("=" * 60)
    print("ТЕСТ ГЕНЕРАЦИИ ДАННЫХ")
    print("=" * 60)
    
    # Проверяем зарегистрированные таблицы
    tables = list(Base.metadata.tables.keys())
    print(f"\nЗарегистрированные таблицы ({len(tables)}): {', '.join(tables[:5])}{'...' if len(tables) > 5 else ''}")
    
    try:
        print("\n⚠ Создание таблиц...")
        Base.metadata.drop_all(bind=engine)  # Очищаем старые таблицы
        Base.metadata.create_all(bind=engine)
        print("✓ Таблицы созданы")
        
        db = SessionLocal()
        
        print("\n⚠ Создание тестового пользователя...")
        user = generate_test_user(db)
        
        # Проверяем, что пользователь действительно в БД
        db_user = db.query(User).filter(User.username == "admin").first()
        if db_user:
            print(f"✓ Пользователь найден в БД: {db_user.username} (ID: {db_user.id})")
        else:
            print("❌ Пользователь НЕ найден в БД")
        
        print("\n✅ ТЕСТ ЗАВЕРШЁН УСПЕШНО!")
        
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    main()