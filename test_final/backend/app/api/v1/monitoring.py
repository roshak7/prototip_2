# backend/app/api/v1/monitoring.py
from fastapi import APIRouter, Depends, HTTPException, status, Query, Path
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timedelta

from app.core.database import get_db
from app.models.monitoring import MonitoringIndicator, IndicatorValue
from app.schemas.monitoring import (
    MonitoringIndicatorResponse,
    MonitoringIndicatorCreate,
    MonitoringIndicatorUpdate,
    IndicatorValueResponse,
    IndicatorValueCreate,
    IndicatorValueUpdate
)
from app.repositories.monitoring import (
    MonitoringIndicatorRepository,
    IndicatorValueRepository
)
from app.core.security import decode_access_token

router = APIRouter(prefix="/monitoring", tags=["Мониторинг показателей"])

# ========== ПОКАЗАТЕЛИ ==========
@router.get("/indicators/", response_model=List[MonitoringIndicatorResponse])
async def get_monitoring_indicators(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    indicator_code: Optional[str] = None,
    lifecycle_stage: Optional[int] = None,
    category: Optional[str] = None,
    indicator_type: Optional[str] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка показателей мониторинга с фильтрацией"""
    indicator_repo = MonitoringIndicatorRepository(db)
    filters = {}
    
    if indicator_code:
        filters["indicator_code"] = indicator_code
    if lifecycle_stage:
        filters["lifecycle_stage"] = lifecycle_stage
    if category:
        filters["category"] = category
    if indicator_type:
        filters["indicator_type"] = indicator_type
    
    indicators = indicator_repo.get_all(skip=skip, limit=limit, filters=filters)
    return indicators

@router.get("/indicators/{indicator_id}", response_model=MonitoringIndicatorResponse)
async def get_monitoring_indicator(
    indicator_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение показателя по ID"""
    indicator_repo = MonitoringIndicatorRepository(db)
    indicator = indicator_repo.get_by_id(indicator_id)
    
    if not indicator:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Показатель с ID {indicator_id} не найден"
        )
    
    return indicator

@router.post("/indicators/", response_model=MonitoringIndicatorResponse, status_code=status.HTTP_201_CREATED)
async def create_monitoring_indicator(
    indicator_create: MonitoringIndicatorCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание нового показателя"""
    indicator_repo = MonitoringIndicatorRepository(db)
    
    # Проверка уникальности кода показателя
    if indicator_repo.get_by_code(indicator_create.indicator_code):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Показатель с кодом {indicator_create.indicator_code} уже существует"
        )
    
    indicator = indicator_repo.create(indicator_create.model_dump())
    return indicator

@router.put("/indicators/{indicator_id}", response_model=MonitoringIndicatorResponse)
async def update_monitoring_indicator(
    indicator_id: int,
    indicator_update: MonitoringIndicatorUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление показателя"""
    indicator_repo = MonitoringIndicatorRepository(db)
    indicator = indicator_repo.get_by_id(indicator_id)
    
    if not indicator:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Показатель с ID {indicator_id} не найден"
        )
    
    updated_indicator = indicator_repo.update(indicator_id, indicator_update.model_dump(exclude_unset=True))
    return updated_indicator

@router.delete("/indicators/{indicator_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_monitoring_indicator(
    indicator_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление показателя"""
    indicator_repo = MonitoringIndicatorRepository(db)
    indicator = indicator_repo.get_by_id(indicator_id)
    
    if not indicator:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Показатель с ID {indicator_id} не найден"
        )
    
    indicator_repo.delete(indicator_id)
    return None

# ========== ЗНАЧЕНИЯ ПОКАЗАТЕЛЕЙ ==========
@router.get("/values/", response_model=List[IndicatorValueResponse])
async def get_indicator_values(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    indicator_id: Optional[int] = None,
    cabinet_id: Optional[int] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка значений показателей с фильтрацией"""
    value_repo = IndicatorValueRepository(db)
    filters = {}
    
    if indicator_id:
        filters["indicator_id"] = indicator_id
    if cabinet_id:
        filters["cabinet_id"] = cabinet_id
    if status:
        filters["status"] = status
    
    values = value_repo.get_all(skip=skip, limit=limit, filters=filters)
    return values

@router.get("/values/{value_id}", response_model=IndicatorValueResponse)
async def get_indicator_value(
    value_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение значения показателя по ID"""
    value_repo = IndicatorValueRepository(db)
    value = value_repo.get_by_id(value_id)
    
    if not value:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Значение показателя с ID {value_id} не найдено"
        )
    
    return value

@router.post("/values/", response_model=IndicatorValueResponse, status_code=status.HTTP_201_CREATED)
async def create_indicator_value(
    value_create: IndicatorValueCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание нового значения показателя"""
    value_repo = IndicatorValueRepository(db)
    
    # Проверка существования показателя
    indicator_repo = MonitoringIndicatorRepository(db)
    if not indicator_repo.get_by_id(value_create.indicator_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Показатель с ID {value_create.indicator_id} не найден"
        )
    
    # Проверка существования шкафа
    from app.repositories.cabinet import CabinetRepository
    cabinet_repo = CabinetRepository(db)
    if not cabinet_repo.get_by_id(value_create.cabinet_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Шкаф с ID {value_create.cabinet_id} не найден"
        )
    
    value = value_repo.create(value_create.model_dump())
    return value

@router.put("/values/{value_id}", response_model=IndicatorValueResponse)
async def update_indicator_value(
    value_id: int,
    value_update: IndicatorValueUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление значения показателя"""
    value_repo = IndicatorValueRepository(db)
    value = value_repo.get_by_id(value_id)
    
    if not value:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Значение показателя с ID {value_id} не найдено"
        )
    
    updated_value = value_repo.update(value_id, value_update.model_dump(exclude_unset=True))
    return updated_value

@router.delete("/values/{value_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_indicator_value(
    value_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление значения показателя"""
    value_repo = IndicatorValueRepository(db)
    value = value_repo.get_by_id(value_id)
    
    if not value:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Значение показателя с ID {value_id} не найдено"
        )
    
    value_repo.delete(value_id)
    return None

# ========== СПЕЦИАЛИЗИРОВАННЫЕ ЭНДПОИНТЫ ==========
@router.get("/indicators/code/{indicator_code}", response_model=MonitoringIndicatorResponse)
async def get_indicator_by_code(
    indicator_code: str,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение показателя по коду"""
    indicator_repo = MonitoringIndicatorRepository(db)
    indicator = indicator_repo.get_by_code(indicator_code)
    
    if not indicator:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Показатель с кодом {indicator_code} не найден"
        )
    
    return indicator

@router.get("/indicators/stage/{stage}", response_model=List[MonitoringIndicatorResponse])
async def get_indicators_by_stage(
    stage: int = Path(..., ge=1, le=7),  # ИСПРАВЛЕНО: используем Path вместо Query
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение показателей по этапу ЖЦ (1-7)"""
    indicator_repo = MonitoringIndicatorRepository(db)
    indicators = indicator_repo.get_by_stage(stage)
    return indicators

@router.get("/values/indicator/{indicator_id}", response_model=List[IndicatorValueResponse])
async def get_values_by_indicator(
    indicator_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение всех значений для конкретного показателя"""
    value_repo = IndicatorValueRepository(db)
    values = value_repo.get_by_indicator_id(indicator_id)
    return values

@router.get("/values/cabinet/{cabinet_id}", response_model=List[IndicatorValueResponse])
async def get_values_by_cabinet(
    cabinet_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение всех значений для конкретного шкафа"""
    value_repo = IndicatorValueRepository(db)
    values = value_repo.get_by_cabinet_id(cabinet_id)
    return values

@router.get("/values/recent", response_model=List[IndicatorValueResponse])
async def get_recent_values(
    days: int = Query(30, ge=1, le=365),
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение недавних значений показателей (за последние N дней)"""
    value_repo = IndicatorValueRepository(db)
    values = value_repo.get_recent_values(days)
    return values

@router.get("/values/status/{status}", response_model=List[IndicatorValueResponse])
async def get_values_by_status(
    status: str,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение значений показателей по статусу"""
    value_repo = IndicatorValueRepository(db)
    values = value_repo.get_by_status(status)
    return values