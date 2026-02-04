# backend/app/repositories/section.py
from typing import Optional, List
from sqlalchemy.orm import Session
from .base import BaseRepository
from app.models.product_hierarchy import Section

class SectionRepository(BaseRepository[Section]):
    """Репозиторий для работы с секциями"""
    
    def __init__(self, db: Session):
        super().__init__(db, Section)
    
    def get_by_identifier(self, identifier: str) -> Optional[Section]:
        """Получение секции по идентификатору"""
        return self.db.query(Section).filter(Section.identifier == identifier).first()
    
    def get_by_zzi_cipher(self, zzi_cipher: str) -> Optional[Section]:
        """Получение секции по шифру ЗЗИ"""
        return self.db.query(Section).filter(Section.zzi_cipher == zzi_cipher).first()
    
    def get_by_contract_number(self, contract_number: str) -> list[Section]:
        """Получение секций по номеру договора"""
        return self.db.query(Section).filter(Section.contract_number == contract_number).all()
    
    def get_sections_by_status(self, zzi_status: str) -> list[Section]:
        """Получение секций по статусу ЗЗИ"""
        return self.db.query(Section).filter(Section.zzi_status == zzi_status).all()
    
    def get_sections_by_safety_class(self, safety_class: str) -> list[Section]:
        """Получение секций по классу безопасности"""
        return self.db.query(Section).filter(Section.safety_class == safety_class).all()
    
    def get_overdue_sections(self) -> list[Section]:
        """Получение секций с просроченной датой отгрузки"""
        from datetime import datetime
        return self.db.query(Section).filter(
            Section.planned_shipment_date < datetime.utcnow(),
            Section.actual_shipment_date == None
        ).all()