# backend/app/repositories/procurement.py
from sqlalchemy.orm import Session
from typing import Optional, List
from .base import BaseRepository
from app.models.procurement import ProcurementRecord, ProcurementStatus, WarehouseRecord

class ProcurementRepository(BaseRepository[ProcurementRecord]):
    """Репозиторий для работы с закупками"""
    
    def __init__(self, db: Session):
        super().__init__(db, ProcurementRecord)
    
    def get_by_component_id(self, component_id: int) -> List[ProcurementRecord]:
        """Получение закупок по ID компонента"""
        return self.db.query(ProcurementRecord).filter(
            ProcurementRecord.component_id == component_id
        ).all()
    
    def get_by_status(self, status: ProcurementStatus) -> List[ProcurementRecord]:
        """Получение закупок по статусу"""
        return self.db.query(ProcurementRecord).filter(
            ProcurementRecord.procurement_status == status
        ).all()
    
    def get_by_supplier(self, supplier_name: str) -> List[ProcurementRecord]:
        """Получение закупок по поставщику"""
        return self.db.query(ProcurementRecord).filter(
            ProcurementRecord.supplier_name == supplier_name
        ).all()
    
    def get_overdue_procurements(self) -> List[ProcurementRecord]:
        """Получение просроченных закупок"""
        from datetime import datetime
        return self.db.query(ProcurementRecord).filter(
            ProcurementRecord.procurement_status.in_([
                ProcurementStatus.ЗАЯВКА_ОФОРМЛЕНА,
                ProcurementStatus.В_РАБОТЕ,
                ProcurementStatus.ЗАКАЗАН
            ]),
            ProcurementRecord.planned_delivery_date < datetime.utcnow(),
            ProcurementRecord.actual_delivery_date == None
        ).all()
    
    def get_defective_procurements(self) -> List[ProcurementRecord]:
        """Получение дефектных закупок"""
        return self.db.query(ProcurementRecord).filter(
            ProcurementRecord.is_defective == True
        ).all()

class WarehouseRepository(BaseRepository[WarehouseRecord]):
    """Репозиторий для работы со складскими записями"""
    
    def __init__(self, db: Session):
        super().__init__(db, WarehouseRecord)
    
    def get_by_cabinet_id(self, cabinet_id: int) -> List[WarehouseRecord]:
        """Получение складских записей по ID шкафа"""
        return self.db.query(WarehouseRecord).filter(
            WarehouseRecord.cabinet_id == cabinet_id
        ).all()
    
    def get_packed_cabinets(self) -> List[WarehouseRecord]:
        """Получение упакованных шкафов"""
        return self.db.query(WarehouseRecord).filter(
            WarehouseRecord.packaging_status == True
        ).all()
    
    def get_cabinets_with_complete_docs(self) -> List[WarehouseRecord]:
        """Получение шкафов с полной документацией"""
        return self.db.query(WarehouseRecord).filter(
            WarehouseRecord.documentation_complete == True
        ).all()