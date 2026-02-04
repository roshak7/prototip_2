# backend/app/api/v1/cabinets.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.models.product_hierarchy import Cabinet
from app.schemas.product_hierarchy import (
    CabinetResponse,
    CabinetCreate,
    CabinetUpdate
)
from app.repositories.cabinet import CabinetRepository
from app.core.security import decode_access_token

router = APIRouter(prefix="/cabinets", tags=["Шкафы"])

@router.get("/", response_model=List[CabinetResponse])
async def get_cabinets(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    identifier: Optional[str] = None,
    section_id: Optional[int] = None,
    cabinet_type: Optional[str] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка шкафов с фильтрацией"""
    cabinet_repo = CabinetRepository(db)
    filters = {}
    
    if identifier:
        filters["identifier"] = identifier
    if section_id:
        filters["section_id"] = section_id
    if cabinet_type:
        filters["cabinet_type"] = cabinet_type
    
    cabinets = cabinet_repo.get_all(skip=skip, limit=limit, filters=filters)
    return cabinets

@router.get("/{cabinet_id}", response_model=CabinetResponse)
async def get_cabinet(
    cabinet_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение шкафа по ID"""
    cabinet_repo = CabinetRepository(db)
    cabinet = cabinet_repo.get_by_id(cabinet_id)
    
    if not cabinet:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Шкаф с ID {cabinet_id} не найден"
        )
    
    return cabinet

@router.post("/", response_model=CabinetResponse, status_code=status.HTTP_201_CREATED)
async def create_cabinet(
    cabinet_create: CabinetCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание нового шкафа"""
    cabinet_repo = CabinetRepository(db)
    
    # Проверка существования секции
    from app.repositories.section import SectionRepository
    section_repo = SectionRepository(db)
    if not section_repo.get_by_id(cabinet_create.section_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Секция с ID {cabinet_create.section_id} не найдена"
        )
    
    # Проверка уникальности идентификатора
    if cabinet_repo.get_by_identifier(cabinet_create.identifier):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Шкаф с идентификатором {cabinet_create.identifier} уже существует"
        )
    
    cabinet = cabinet_repo.create(cabinet_create.model_dump())
    return cabinet