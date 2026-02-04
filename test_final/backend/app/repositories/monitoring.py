# backend/app/repositories/monitoring.py
from sqlalchemy.orm import Session
from typing import Optional, List
from .base import BaseRepository
from app.models.monitoring import (
    MonitoringIndicator,
    IndicatorValue,
    IndicatorCategory,
    IndicatorType
)
from datetime import datetime, timedelta

class MonitoringIndicatorRepository(BaseRepository[MonitoringIndicator]):
    """Репозиторий для работы с показателями мониторинга"""
    
    def __init__(self, db: Session):
        super().__init__(db, MonitoringIndicator)
    
    def get_by_code(self, indicator_code: str) -> Optional[MonitoringIndicator]:
        """Получение показателя по коду"""
        return self.db.query(MonitoringIndicator).filter(
            MonitoringIndicator.indicator_code == indicator_code
        ).first()
    
    def get_by_stage(self, lifecycle_stage: int) -> List[MonitoringIndicator]:
        """Получение показателей по этапу ЖЦ"""
        return self.db.query(MonitoringIndicator).filter(
            MonitoringIndicator.lifecycle_stage == lifecycle_stage
        ).all()
    
    def get_by_category(self, category: IndicatorCategory) -> List[MonitoringIndicator]:
        """Получение показателей по категории"""
        return self.db.query(MonitoringIndicator).filter(
            MonitoringIndicator.category == category
        ).all()
    
    def get_by_type(self, indicator_type: IndicatorType) -> List[MonitoringIndicator]:
        """Получение показателей по типу"""
        return self.db.query(MonitoringIndicator).filter(
            MonitoringIndicator.indicator_type == indicator_type
        ).all()

class IndicatorValueRepository(BaseRepository[IndicatorValue]):
    """Репозиторий для работы со значениями показателей"""
    
    def __init__(self, db: Session):
        super().__init__(db, IndicatorValue)
    
    def get_by_indicator_id(self, indicator_id: int) -> List[IndicatorValue]:
        """Получение значений по ID показателя"""
        return self.db.query(IndicatorValue).filter(
            IndicatorValue.indicator_id == indicator_id
        ).order_by(IndicatorValue.measurement_date.desc()).all()
    
    def get_by_cabinet_id(self, cabinet_id: int) -> List[IndicatorValue]:
        """Получение значений по ID шкафа"""
        return self.db.query(IndicatorValue).filter(
            IndicatorValue.cabinet_id == cabinet_id
        ).order_by(IndicatorValue.measurement_date.desc()).all()
    
    def get_by_status(self, status: str) -> List[IndicatorValue]:
        """Получение значений по статусу"""
        return self.db.query(IndicatorValue).filter(
            IndicatorValue.status == status
        ).all()
    
    def get_recent_values(self, days: int = 30) -> List[IndicatorValue]:
        """Получение недавних значений (за последние N дней)"""
        date_from = datetime.utcnow() - timedelta(days=days)
        return self.db.query(IndicatorValue).filter(
            IndicatorValue.measurement_date >= date_from
        ).all()
    
    def get_values_by_stage(self, lifecycle_stage: int) -> List[IndicatorValue]:
        """Получение значений по этапу ЖЦ"""
        return self.db.query(IndicatorValue).join(
            MonitoringIndicator,
            IndicatorValue.indicator_id == MonitoringIndicator.id
        ).filter(
            MonitoringIndicator.lifecycle_stage == lifecycle_stage
        ).all()