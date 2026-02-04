# backend/app/repositories/base.py
from typing import TypeVar, Generic, List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import select, update, delete
from datetime import datetime

T = TypeVar('T')

class BaseRepository(Generic[T]):
    """Базовый репозиторий для CRUD операций"""
    
    def __init__(self, db: Session, model: T):
        self.db = db
        self.model = model
    
    def get_by_id(self, id: int) -> Optional[T]:
        """Получение записи по ID"""
        return self.db.query(self.model).filter(self.model.id == id).first()
    
    def get_all(
        self,
        skip: int = 0,
        limit: int = 100,
        filters: Optional[Dict[str, Any]] = None,
        order_by = None
    ) -> List[T]:
        """Получение списка записей с фильтрацией и пагинацией"""
        query = self.db.query(self.model)
        
        # Применение фильтров
        if filters:
            for key, value in filters.items():
                if hasattr(self.model, key):
                    query = query.filter(getattr(self.model, key) == value)
        
        # Сортировка
        if order_by is not None:
            query = query.order_by(order_by)
        
        return query.offset(skip).limit(limit).all()
    
    def create(self, data: Dict[str, Any]) -> T:
        """Создание новой записи"""
        obj = self.model(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj
    
    def update(self, id: int, data: Dict[str, Any]) -> Optional[T]:
        """Обновление записи"""
        obj = self.get_by_id(id)
        if not obj:
            return None
        
        for key, value in data.items():
            if hasattr(obj, key):
                setattr(obj, key, value)
        
        obj.updated_at = datetime.utcnow() if hasattr(obj, 'updated_at') else None
        self.db.commit()
        self.db.refresh(obj)
        return obj
    
    def delete(self, id: int) -> bool:
        """Удаление записи"""
        obj = self.get_by_id(id)
        if not obj:
            return False
        
        self.db.delete(obj)
        self.db.commit()
        return True
    
    def count(self, filters: Optional[Dict[str, Any]] = None) -> int:
        """Подсчёт количества записей"""
        query = self.db.query(self.model)
        
        if filters:
            for key, value in filters.items():
                if hasattr(self.model, key):
                    query = query.filter(getattr(self.model, key) == value)
        
        return query.count()