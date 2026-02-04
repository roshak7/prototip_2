# backend/app/repositories/production_stage.py
from sqlalchemy.orm import Session
from typing import Optional, List
from .base import BaseRepository
from app.models.production_stage import ProductionStage, ProductionStageType
from datetime import datetime

class ProductionStageRepository(BaseRepository[ProductionStage]):
    """Репозиторий для работы с производственными этапами"""
    
    def __init__(self, db: Session):
        super().__init__(db, ProductionStage)
    
    def get_by_cabinet_id(self, cabinet_id: int) -> List[ProductionStage]:
        """Получение этапов по ID шкафа"""
        return self.db.query(ProductionStage).filter(
            ProductionStage.cabinet_id == cabinet_id
        ).order_by(ProductionStage.planned_start_date).all()
    
    def get_by_stage_type(self, stage_type: ProductionStageType) -> List[ProductionStage]:
        """Получение этапов по типу"""
        return self.db.query(ProductionStage).filter(
            ProductionStage.stage_type == stage_type
        ).all()
    
    def get_completed_stages(self, cabinet_id: Optional[int] = None) -> List[ProductionStage]:
        """Получение завершённых этапов"""
        query = self.db.query(ProductionStage).filter(ProductionStage.is_completed == True)
        
        if cabinet_id:
            query = query.filter(ProductionStage.cabinet_id == cabinet_id)
        
        return query.all()
    
    def get_pending_stages(self) -> List[ProductionStage]:
        """Получение незавершённых этапов"""
        return self.db.query(ProductionStage).filter(
            ProductionStage.is_completed == False
        ).all()
    
    def get_delayed_stages(self) -> List[ProductionStage]:
        """Получение задержанных этапов"""
        return self.db.query(ProductionStage).filter(
            ProductionStage.is_delayed == True
        ).all()
    
    def get_stages_by_responsible(self, user_id: int) -> List[ProductionStage]:
        """Получение этапов по ответственному"""
        return self.db.query(ProductionStage).filter(
            ProductionStage.responsible_user_id == user_id
        ).all()
    
    def get_overdue_stages(self) -> List[ProductionStage]:
        """Получение просроченных этапов (фактическая дата окончания > плановой)"""
        return self.db.query(ProductionStage).filter(
            ProductionStage.is_completed == False,
            ProductionStage.planned_end_date < datetime.utcnow()
        ).all()