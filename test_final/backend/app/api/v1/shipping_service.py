# backend/app/api/v1/shipping_service.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timedelta

from app.core.database import get_db
from app.models.shipping import ShippingRecord
from app.models.service import ServiceEvent
from app.schemas.shipping_service import (
    ShippingRecordResponse,
    ShippingRecordCreate,
    ShippingRecordUpdate,
    ServiceEventResponse,
    ServiceEventCreate,
    ServiceEventUpdate
)
from app.repositories.shipping_service import ShippingRepository, ServiceRepository
from app.core.security import decode_access_token

router = APIRouter(prefix="/shipping-service", tags=["Отгрузка и сервис"])

# ========== ОТГРУЗКА ==========
@router.get("/shipping/", response_model=List[ShippingRecordResponse])
async def get_shipping_records(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    cabinet_id: Optional[int] = None,
    recipient: Optional[str] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка отгрузок с фильтрацией"""
    shipping_repo = ShippingRepository(db)
    filters = {}
    
    if cabinet_id:
        filters["cabinet_id"] = cabinet_id
    if recipient:
        filters["recipient"] = recipient
    
    records = shipping_repo.get_all(skip=skip, limit=limit, filters=filters)
    return records

@router.get("/shipping/{shipping_id}", response_model=ShippingRecordResponse)
async def get_shipping_record(
    shipping_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение записи отгрузки по ID"""
    shipping_repo = ShippingRepository(db)
    record = shipping_repo.get_by_id(shipping_id)
    
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Запись отгрузки с ID {shipping_id} не найдена"
        )
    
    return record

@router.post("/shipping/", response_model=ShippingRecordResponse, status_code=status.HTTP_201_CREATED)
async def create_shipping_record(
    record_create: ShippingRecordCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание новой записи отгрузки"""
    shipping_repo = ShippingRepository(db)
    
    # Проверка существования шкафа
    from app.repositories.cabinet import CabinetRepository
    cabinet_repo = CabinetRepository(db)
    if not cabinet_repo.get_by_id(record_create.cabinet_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Шкаф с ID {record_create.cabinet_id} не найден"
        )
    
    record = shipping_repo.create(record_create.model_dump())
    return record

@router.put("/shipping/{shipping_id}", response_model=ShippingRecordResponse)
async def update_shipping_record(
    shipping_id: int,
    record_update: ShippingRecordUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление записи отгрузки"""
    shipping_repo = ShippingRepository(db)
    record = shipping_repo.get_by_id(shipping_id)
    
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Запись отгрузки с ID {shipping_id} не найдена"
        )
    
    updated_record = shipping_repo.update(shipping_id, record_update.model_dump(exclude_unset=True))
    return updated_record

@router.delete("/shipping/{shipping_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_shipping_record(
    shipping_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление записи отгрузки"""
    shipping_repo = ShippingRepository(db)
    record = shipping_repo.get_by_id(shipping_id)
    
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Запись отгрузки с ID {shipping_id} не найдена"
        )
    
    shipping_repo.delete(shipping_id)
    return None

# ========== СЕРВИСНОЕ ОБСЛУЖИВАНИЕ ==========
@router.get("/service/", response_model=List[ServiceEventResponse])
async def get_service_events(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    cabinet_id: Optional[int] = None,
    event_type: Optional[str] = None,
    specialist_user_id: Optional[int] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка сервисных событий с фильтрацией"""
    service_repo = ServiceRepository(db)
    filters = {}
    
    if cabinet_id:
        filters["cabinet_id"] = cabinet_id
    if event_type:
        filters["event_type"] = event_type
    if specialist_user_id:
        filters["specialist_user_id"] = specialist_user_id
    
    events = service_repo.get_all(skip=skip, limit=limit, filters=filters)
    return events

@router.get("/service/{event_id}", response_model=ServiceEventResponse)
async def get_service_event(
    event_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение сервисного события по ID"""
    service_repo = ServiceRepository(db)
    event = service_repo.get_by_id(event_id)
    
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Сервисное событие с ID {event_id} не найдено"
        )
    
    return event

@router.post("/service/", response_model=ServiceEventResponse, status_code=status.HTTP_201_CREATED)
async def create_service_event(
    event_create: ServiceEventCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание нового сервисного события"""
    service_repo = ServiceRepository(db)
    
    # Проверка существования шкафа
    from app.repositories.cabinet import CabinetRepository
    cabinet_repo = CabinetRepository(db)
    if not cabinet_repo.get_by_id(event_create.cabinet_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Шкаф с ID {event_create.cabinet_id} не найден"
        )
    
    event = service_repo.create(event_create.model_dump())
    return event

@router.put("/service/{event_id}", response_model=ServiceEventResponse)
async def update_service_event(
    event_id: int,
    event_update: ServiceEventUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление сервисного события"""
    service_repo = ServiceRepository(db)
    event = service_repo.get_by_id(event_id)
    
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Сервисное событие с ID {event_id} не найдено"
        )
    
    updated_event = service_repo.update(event_id, event_update.model_dump(exclude_unset=True))
    return updated_event

@router.delete("/service/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_service_event(
    event_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление сервисного события"""
    service_repo = ServiceRepository(db)
    event = service_repo.get_by_id(event_id)
    
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Сервисное событие с ID {event_id} не найдено"
        )
    
    service_repo.delete(event_id)
    return None

# ========== СПЕЦИАЛИЗИРОВАННЫЕ ЭНДПОИНТЫ ==========
@router.get("/shipping/cabinet/{cabinet_id}", response_model=ShippingRecordResponse)
async def get_shipping_by_cabinet(
    cabinet_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение отгрузки по ID шкафа"""
    shipping_repo = ShippingRepository(db)
    record = shipping_repo.get_by_cabinet_id(cabinet_id)
    
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Отгрузка для шкафа с ID {cabinet_id} не найдена"
        )
    
    return record

@router.get("/service/cabinet/{cabinet_id}", response_model=List[ServiceEventResponse])
async def get_service_events_by_cabinet(
    cabinet_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение всех сервисных событий для конкретного шкафа"""
    service_repo = ServiceRepository(db)
    events = service_repo.get_by_cabinet_id(cabinet_id)
    return events

@router.get("/service/recent", response_model=List[ServiceEventResponse])
async def get_recent_service_events(
    days: int = Query(30, ge=1, le=365),
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение недавних сервисных событий (за последние N дней)"""
    service_repo = ServiceRepository(db)
    events = service_repo.get_recent_events(days)
    return events