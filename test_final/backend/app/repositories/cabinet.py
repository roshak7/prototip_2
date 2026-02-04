# backend/app/repositories/cabinet.py
from typing import Optional, List
from sqlalchemy.orm import Session
from typing import Optional, List
from .base import BaseRepository
from app.models.product_hierarchy import Cabinet

class CabinetRepository(BaseRepository[Cabinet]):
    """Репозиторий для работы со шкафами"""
    
    def __init__(self, db: Session):
        super().__init__(db, Cabinet)
    
    def get_by_identifier(self, identifier: str) -> Optional[Cabinet]:
        """Получение шкафа по идентификатору"""
        return self.db.query(Cabinet).filter(Cabinet.identifier == identifier).first()
    
    def get_by_kks_code(self, kks_code: str) -> Optional[Cabinet]:
        """Получение шкафа по KKS коду"""
        return self.db.query(Cabinet).filter(Cabinet.kks_code == kks_code).first()
    
    def get_by_section_id(self, section_id: int) -> List[Cabinet]:
        """Получение шкафов по ID секции"""
        return self.db.query(Cabinet).filter(Cabinet.section_id == section_id).all()
    
    def get_by_cabinet_type(self, cabinet_type: str) -> List[Cabinet]:
        """Получение шкафов по типу"""
        return self.db.query(Cabinet).filter(Cabinet.cabinet_type == cabinet_type).all()
    
    def get_cabinets_with_production_stages(self, section_id: Optional[int] = None) -> List[Cabinet]:
        """Получение шкафов с производственными этапами"""
        query = self.db.query(Cabinet).join(Cabinet.production_stages)
        
        if section_id:
            query = query.filter(Cabinet.section_id == section_id)
        
        return query.distinct().all()
    
    def get_cabinets_by_status(self, is_completed: bool) -> List[Cabinet]:
        """Получение шкафов по статусу завершения производства"""
        from app.models.production_stage import ProductionStage
        
        query = self.db.query(Cabinet).join(Cabinet.production_stages)
        
        if is_completed:
            # Шкафы, у которых все этапы завершены
            query = query.filter(ProductionStage.is_completed == True)
        else:
            # Шкафы, у которых есть незавершённые этапы
            query = query.filter(ProductionStage.is_completed == False)
        
        return query.distinct().all()