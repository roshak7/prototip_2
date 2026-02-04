# backend/app/api/v1/sections.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from app.core.database import get_db
from app.models.product_hierarchy import Section
from app.schemas.product_hierarchy import (
    SectionResponse,
    SectionCreate,
    SectionUpdate
)
from app.repositories.section import SectionRepository
from app.core.security import decode_access_token

router = APIRouter(prefix="/sections", tags=["Секции"])

@router.get("/", response_model=List[SectionResponse])
async def get_sections(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    identifier: Optional[str] = None,
    zzi_status: Optional[str] = None,
    safety_class: Optional[str] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка секций с фильтрацией"""
    section_repo = SectionRepository(db)
    filters = {}
    
    if identifier:
        filters["identifier"] = identifier
    if zzi_status:
        filters["zzi_status"] = zzi_status
    if safety_class:
        filters["safety_class"] = safety_class
    
    sections = section_repo.get_all(skip=skip, limit=limit, filters=filters)
    return sections

@router.get("/{section_id}", response_model=SectionResponse)
async def get_section(
    section_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение секции по ID"""
    section_repo = SectionRepository(db)
    section = section_repo.get_by_id(section_id)
    
    if not section:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Секция с ID {section_id} не найдена"
        )
    
    return section

@router.post("/", response_model=SectionResponse, status_code=status.HTTP_201_CREATED)
async def create_section(
    section_create: SectionCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание новой секции"""
    section_repo = SectionRepository(db)
    
    # Проверка уникальности идентификатора
    if section_repo.get_by_identifier(section_create.identifier):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Секция с идентификатором {section_create.identifier} уже существует"
        )
    
    section = section_repo.create(section_create.model_dump())
    return section

@router.put("/{section_id}", response_model=SectionResponse)
async def update_section(
    section_id: int,
    section_update: SectionUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление секции"""
    section_repo = SectionRepository(db)
    section = section_repo.get_by_id(section_id)
    
    if not section:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Секция с ID {section_id} не найдена"
        )
    
    updated_section = section_repo.update(section_id, section_update.model_dump(exclude_unset=True))
    return updated_section

@router.delete("/{section_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_section(
    section_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление секции"""
    section_repo = SectionRepository(db)
    section = section_repo.get_by_id(section_id)
    
    if not section:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Секция с ID {section_id} не найдена"
        )
    
    section_repo.delete(section_id)
    return None