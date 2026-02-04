# backend/app/api/v1/production_stages.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.models.production_stage import ProductionStage
from app.schemas.production_stage import (
    ProductionStageResponse,
    ProductionStageCreate,
    ProductionStageUpdate
)
from app.repositories.production_stage import ProductionStageRepository
from app.core.security import decode_access_token

router = APIRouter(prefix="/production-stages", tags=["Производственные этапы"])

@router.get("/", response_model=List[ProductionStageResponse])
async def get_production_stages(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    cabinet_id: Optional[int] = None,
    stage_type: Optional[str] = None,
    is_completed: Optional[bool] = None,
    is_delayed: Optional[bool] = None,
    responsible_user_id: Optional[int] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка производственных этапов с фильтрацией"""
    stage_repo = ProductionStageRepository(db)
    filters = {}
    
    if cabinet_id:
        filters["cabinet_id"] = cabinet_id
    if stage_type:
        filters["stage_type"] = stage_type
    if is_completed is not None:
        filters["is_completed"] = is_completed
    if is_delayed is not None:
        filters["is_delayed"] = is_delayed
    if responsible_user_id:
        filters["responsible_user_id"] = responsible_user_id
    
    stages = stage_repo.get_all(skip=skip, limit=limit, filters=filters)
    return stages

@router.get("/{stage_id}", response_model=ProductionStageResponse)
async def get_production_stage(
    stage_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение производственного этапа по ID"""
    stage_repo = ProductionStageRepository(db)
    stage = stage_repo.get_by_id(stage_id)
    
    if not stage:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Производственный этап с ID {stage_id} не найден"
        )
    
    return stage

@router.post("/", response_model=ProductionStageResponse, status_code=status.HTTP_201_CREATED)
async def create_production_stage(
    stage_create: ProductionStageCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание нового производственного этапа"""
    stage_repo = ProductionStageRepository(db)
    
    # Проверка существования шкафа
    from app.repositories.cabinet import CabinetRepository
    cabinet_repo = CabinetRepository(db)
    if not cabinet_repo.get_by_id(stage_create.cabinet_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Шкаф с ID {stage_create.cabinet_id} не найден"
        )
    
    stage = stage_repo.create(stage_create.model_dump())
    return stage

@router.put("/{stage_id}", response_model=ProductionStageResponse)
async def update_production_stage(
    stage_id: int,
    stage_update: ProductionStageUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление производственного этапа"""
    stage_repo = ProductionStageRepository(db)
    stage = stage_repo.get_by_id(stage_id)
    
    if not stage:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Производственный этап с ID {stage_id} не найден"
        )
    
    updated_stage = stage_repo.update(stage_id, stage_update.model_dump(exclude_unset=True))
    return updated_stage

@router.delete("/{stage_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_production_stage(
    stage_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление производственного этапа"""
    stage_repo = ProductionStageRepository(db)
    stage = stage_repo.get_by_id(stage_id)
    
    if not stage:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Производственный этап с ID {stage_id} не найден"
        )
    
    stage_repo.delete(stage_id)
    return None

# ========== СПЕЦИАЛИЗИРОВАННЫЕ ЭНДПОИНТЫ ==========
@router.get("/cabinet/{cabinet_id}", response_model=List[ProductionStageResponse])
async def get_stages_by_cabinet(
    cabinet_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение всех этапов для конкретного шкафа"""
    stage_repo = ProductionStageRepository(db)
    stages = stage_repo.get_by_cabinet_id(cabinet_id)
    return stages

@router.get("/overdue", response_model=List[ProductionStageResponse])
async def get_overdue_stages(
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение просроченных этапов"""
    stage_repo = ProductionStageRepository(db)
    stages = stage_repo.get_overdue_stages()
    return stages

@router.get("/delayed", response_model=List[ProductionStageResponse])
async def get_delayed_stages(
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение задержанных этапов"""
    stage_repo = ProductionStageRepository(db)
    stages = stage_repo.get_delayed_stages()
    return stages

@router.get("/responsible/{user_id}", response_model=List[ProductionStageResponse])
async def get_stages_by_responsible(
    user_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение этапов по ответственному"""
    stage_repo = ProductionStageRepository(db)
    stages = stage_repo.get_stages_by_responsible(user_id)
    return stages