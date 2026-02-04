# backend/app/api/v1/procurement.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.models.procurement import ProcurementRecord, WarehouseRecord
from app.schemas.procurement import (
    ProcurementRecordResponse,
    ProcurementRecordCreate,
    ProcurementRecordUpdate,
    WarehouseRecordResponse,
    WarehouseRecordCreate,
    WarehouseRecordUpdate
)
from app.repositories.procurement import ProcurementRepository, WarehouseRepository
from app.core.security import decode_access_token

router = APIRouter(prefix="/procurement", tags=["Закупки и склад"])

# ========== ЗАКУПКИ ==========
@router.get("/records/", response_model=List[ProcurementRecordResponse])
async def get_procurement_records(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    component_id: Optional[int] = None,
    procurement_status: Optional[str] = None,
    supplier_name: Optional[str] = None,
    is_defective: Optional[bool] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка закупок с фильтрацией"""
    procurement_repo = ProcurementRepository(db)
    filters = {}
    
    if component_id:
        filters["component_id"] = component_id
    if procurement_status:
        filters["procurement_status"] = procurement_status
    if supplier_name:
        filters["supplier_name"] = supplier_name
    if is_defective is not None:
        filters["is_defective"] = is_defective
    
    records = procurement_repo.get_all(skip=skip, limit=limit, filters=filters)
    return records

@router.get("/records/{record_id}", response_model=ProcurementRecordResponse)
async def get_procurement_record(
    record_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение записи закупки по ID"""
    procurement_repo = ProcurementRepository(db)
    record = procurement_repo.get_by_id(record_id)
    
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Запись закупки с ID {record_id} не найдена"
        )
    
    return record

@router.post("/records/", response_model=ProcurementRecordResponse, status_code=status.HTTP_201_CREATED)
async def create_procurement_record(
    record_create: ProcurementRecordCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание новой записи закупки"""
    procurement_repo = ProcurementRepository(db)
    
    # Проверка существования компонента
    from app.repositories.component import ComponentRepository
    component_repo = ComponentRepository(db)
    if not component_repo.get_by_id(record_create.component_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Компонент с ID {record_create.component_id} не найден"
        )
    
    record = procurement_repo.create(record_create.model_dump())
    return record

@router.put("/records/{record_id}", response_model=ProcurementRecordResponse)
async def update_procurement_record(
    record_id: int,
    record_update: ProcurementRecordUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление записи закупки"""
    procurement_repo = ProcurementRepository(db)
    record = procurement_repo.get_by_id(record_id)
    
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Запись закупки с ID {record_id} не найдена"
        )
    
    updated_record = procurement_repo.update(record_id, record_update.model_dump(exclude_unset=True))
    return updated_record

@router.delete("/records/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_procurement_record(
    record_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление записи закупки"""
    procurement_repo = ProcurementRepository(db)
    record = procurement_repo.get_by_id(record_id)
    
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Запись закупки с ID {record_id} не найдена"
        )
    
    procurement_repo.delete(record_id)
    return None

# ========== СКЛАД ==========
@router.get("/warehouse/", response_model=List[WarehouseRecordResponse])
async def get_warehouse_records(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    cabinet_id: Optional[int] = None,
    packaging_status: Optional[bool] = None,
    documentation_complete: Optional[bool] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка складских записей с фильтрацией"""
    warehouse_repo = WarehouseRepository(db)
    filters = {}
    
    if cabinet_id:
        filters["cabinet_id"] = cabinet_id
    if packaging_status is not None:
        filters["packaging_status"] = packaging_status
    if documentation_complete is not None:
        filters["documentation_complete"] = documentation_complete
    
    records = warehouse_repo.get_all(skip=skip, limit=limit, filters=filters)
    return records

@router.get("/warehouse/{record_id}", response_model=WarehouseRecordResponse)
async def get_warehouse_record(
    record_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение складской записи по ID"""
    warehouse_repo = WarehouseRepository(db)
    record = warehouse_repo.get_by_id(record_id)
    
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Складская запись с ID {record_id} не найдена"
        )
    
    return record

@router.post("/warehouse/", response_model=WarehouseRecordResponse, status_code=status.HTTP_201_CREATED)
async def create_warehouse_record(
    record_create: WarehouseRecordCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание новой складской записи"""
    warehouse_repo = WarehouseRepository(db)
    
    # Проверка существования шкафа
    from app.repositories.cabinet import CabinetRepository
    cabinet_repo = CabinetRepository(db)
    if not cabinet_repo.get_by_id(record_create.cabinet_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Шкаф с ID {record_create.cabinet_id} не найден"
        )
    
    record = warehouse_repo.create(record_create.model_dump())
    return record

@router.put("/warehouse/{record_id}", response_model=WarehouseRecordResponse)
async def update_warehouse_record(
    record_id: int,
    record_update: WarehouseRecordUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление складской записи"""
    warehouse_repo = WarehouseRepository(db)
    record = warehouse_repo.get_by_id(record_id)
    
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Складская запись с ID {record_id} не найдена"
        )
    
    updated_record = warehouse_repo.update(record_id, record_update.model_dump(exclude_unset=True))
    return updated_record

@router.delete("/warehouse/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_warehouse_record(
    record_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление складской записи"""
    warehouse_repo = WarehouseRepository(db)
    record = warehouse_repo.get_by_id(record_id)
    
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Складская запись с ID {record_id} не найдена"
        )
    
    warehouse_repo.delete(record_id)
    return None

# ========== СПЕЦИАЛИЗИРОВАННЫЕ ЭНДПОИНТЫ ==========
@router.get("/records/overdue", response_model=List[ProcurementRecordResponse])
async def get_overdue_procurements(
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение просроченных закупок"""
    procurement_repo = ProcurementRepository(db)
    records = procurement_repo.get_overdue_procurements()
    return records

@router.get("/records/defective", response_model=List[ProcurementRecordResponse])
async def get_defective_procurements(
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение дефектных закупок"""
    procurement_repo = ProcurementRepository(db)
    records = procurement_repo.get_defective_procurements()
    return records

@router.get("/warehouse/packed", response_model=List[WarehouseRecordResponse])
async def get_packed_cabinets(
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение упакованных шкафов"""
    warehouse_repo = WarehouseRepository(db)
    records = warehouse_repo.get_packed_cabinets()
    return records

@router.get("/warehouse/complete-docs", response_model=List[WarehouseRecordResponse])
async def get_cabinets_with_complete_docs(
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение шкафов с полной документацией"""
    warehouse_repo = WarehouseRepository(db)
    records = warehouse_repo.get_cabinets_with_complete_docs()
    return records