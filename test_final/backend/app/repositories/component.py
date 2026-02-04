# backend/app/repositories/component.py
from typing import Optional, List
from sqlalchemy.orm import Session
from typing import Optional, List
from .base import BaseRepository
from app.models.product_hierarchy import Component

class ComponentRepository(BaseRepository[Component]):
    """Репозиторий для работы с компонентами"""
    
    def __init__(self, db: Session):
        super().__init__(db, Component)
    
    def get_by_identifier(self, identifier: str) -> Optional[Component]:
        """Получение компонента по идентификатору"""
        return self.db.query(Component).filter(Component.identifier == identifier).first()
    
    def get_by_article_number(self, article_number: str) -> List[Component]:
        """Получение компонентов по артикулу"""
        return self.db.query(Component).filter(Component.article_number == article_number).all()
    
    def get_by_node_id(self, node_id: int) -> List[Component]:
        """Получение компонентов по ID узла"""
        return self.db.query(Component).filter(Component.node_id == node_id).all()
    
    def get_by_component_type(self, component_type: str) -> List[Component]:
        """Получение компонентов по типу (ПКИ/ДСЕ)"""
        return self.db.query(Component).filter(Component.component_type == component_type).all()
    
    def get_components_with_procurement(self) -> List[Component]:
        """Получение компонентов с записями закупок"""
        return self.db.query(Component).join(Component.procurement_records).distinct().all()