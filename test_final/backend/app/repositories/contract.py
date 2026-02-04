# backend/app/repositories/contract.py
from typing import Optional, List
from sqlalchemy.orm import Session
from typing import Optional, List
from .base import BaseRepository
from app.models.contract import Contract, ZZIRecord

class ContractRepository(BaseRepository[Contract]):
    """Репозиторий для работы с договорами"""
    
    def __init__(self, db: Session):
        super().__init__(db, Contract)
    
    def get_by_contract_number(self, contract_number: str) -> Optional[Contract]:
        """Получение договора по номеру"""
        return self.db.query(Contract).filter(Contract.contract_number == contract_number).first()
    
    def get_by_section_id(self, section_id: int) -> Optional[Contract]:
        """Получение договора по ID секции"""
        return self.db.query(Contract).filter(Contract.section_id == section_id).first()
    
    def get_contracts_by_customer(self, customer_name: str) -> List[Contract]:
        """Получение договоров по заказчику"""
        return self.db.query(Contract).filter(Contract.customer_name == customer_name).all()
    
    def get_overdue_contracts(self) -> List[Contract]:
        """Получение договоров с просроченной датой отгрузки"""
        from datetime import datetime
        return self.db.query(Contract).filter(
            Contract.planned_shipment_date < datetime.utcnow()
        ).all()

class ZZIRepository(BaseRepository[ZZIRecord]):
    """Репозиторий для работы с ЗЗИ"""
    
    def __init__(self, db: Session):
        super().__init__(db, ZZIRecord)
    
    def get_by_zzi_cipher(self, zzi_cipher: str) -> Optional[ZZIRecord]:
        """Получение ЗЗИ по шифру"""
        return self.db.query(ZZIRecord).filter(ZZIRecord.zzi_cipher == zzi_cipher).first()
    
    def get_by_contract_id(self, contract_id: int) -> List[ZZIRecord]:
        """Получение ЗЗИ по ID договора"""
        return self.db.query(ZZIRecord).filter(ZZIRecord.contract_id == contract_id).all()
    
    def get_zzi_by_status(self, zzi_status: str) -> List[ZZIRecord]:
        """Получение ЗЗИ по статусу"""
        return self.db.query(ZZIRecord).filter(ZZIRecord.zzi_status == zzi_status).all()