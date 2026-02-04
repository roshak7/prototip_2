# backend/app/repositories/node.py
from typing import Optional, List
from sqlalchemy.orm import Session
from typing import Optional, List
from .base import BaseRepository
from app.models.product_hierarchy import Node

class NodeRepository(BaseRepository[Node]):
    """Репозиторий для работы с узлами"""
    
    def __init__(self, db: Session):
        super().__init__(db, Node)
    
    def get_by_identifier(self, identifier: str) -> Optional[Node]:
        """Получение узла по идентификатору"""
        return self.db.query(Node).filter(Node.identifier == identifier).first()
    
    def get_by_kks_code(self, kks_code: str) -> Optional[Node]:
        """Получение узла по KKS коду"""
        return self.db.query(Node).filter(Node.kks_code == kks_code).first()
    
    def get_by_cabinet_id(self, cabinet_id: int) -> List[Node]:
        """Получение узлов по ID шкафа"""
        return self.db.query(Node).filter(Node.cabinet_id == cabinet_id).all()
    
    def get_by_node_type(self, node_type: str) -> List[Node]:
        """Получение узлов по типу"""
        return self.db.query(Node).filter(Node.node_type == node_type).all()