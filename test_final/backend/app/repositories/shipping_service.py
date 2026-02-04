# backend/app/repositories/shipping_service.py
from sqlalchemy.orm import Session
from typing import Optional, List
from .base import BaseRepository
from app.models.shipping import ShippingRecord
from app.models.service import ServiceEvent, ServiceEventType

class ShippingRepository(BaseRepository[ShippingRecord]):
    """Репозиторий для работы с отгрузками"""
    
    def __init__(self, db: Session):
        super().__init__(db, ShippingRecord)
    
    def get_by_cabinet_id(self, cabinet_id: int) -> Optional[ShippingRecord]:
        """Получение отгрузки по ID шкафа"""
        return self.db.query(ShippingRecord).filter(
            ShippingRecord.cabinet_id == cabinet_id
        ).first()
    
    def get_by_shipping_date_range(self, start_date, end_date) -> List[ShippingRecord]:
        """Получение отгрузок по диапазону дат"""
        return self.db.query(ShippingRecord).filter(
            ShippingRecord.shipping_date >= start_date,
            ShippingRecord.shipping_date <= end_date
        ).all()
    
    def get_by_recipient(self, recipient: str) -> List[ShippingRecord]:
        """Получение отгрузок по получателю"""
        return self.db.query(ShippingRecord).filter(
            ShippingRecord.recipient == recipient
        ).all()

class ServiceRepository(BaseRepository[ServiceEvent]):
    """Репозиторий для работы с сервисными событиями"""
    
    def __init__(self, db: Session):
        super().__init__(db, ServiceEvent)
    
    def get_by_cabinet_id(self, cabinet_id: int) -> List[ServiceEvent]:
        """Получение сервисных событий по ID шкафа"""
        return self.db.query(ServiceEvent).filter(
            ServiceEvent.cabinet_id == cabinet_id
        ).order_by(ServiceEvent.event_date.desc()).all()
    
    def get_by_event_type(self, event_type: ServiceEventType) -> List[ServiceEvent]:
        """Получение сервисных событий по типу"""
        return self.db.query(ServiceEvent).filter(
            ServiceEvent.event_type == event_type
        ).all()
    
    def get_by_specialist(self, specialist_user_id: int) -> List[ServiceEvent]:
        """Получение сервисных событий по специалисту"""
        return self.db.query(ServiceEvent).filter(
            ServiceEvent.specialist_user_id == specialist_user_id
        ).all()
    
    def get_recent_events(self, days: int = 30) -> List[ServiceEvent]:
        """Получение недавних событий (за последние N дней)"""
        from datetime import datetime, timedelta
        date_from = datetime.utcnow() - timedelta(days=days)
        return self.db.query(ServiceEvent).filter(
            ServiceEvent.event_date >= date_from
        ).all()