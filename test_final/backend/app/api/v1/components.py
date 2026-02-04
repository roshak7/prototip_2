# backend/app/api/v1/components.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.models.product_hierarchy import Component
from app.schemas.product_hierarchy import (
    ComponentResponse,
    ComponentCreate,
    ComponentUpdate
)
from app.repositories.component import ComponentRepository
from app.core.security import decode_access_token

router = APIRouter(prefix="/components", tags=["Компоненты"])

@router.get("/", response_model=List[ComponentResponse])
async def get_components(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    identifier: Optional[str] = None,
    node_id: Optional[int] = None,
    component_type: Optional[str] = None,
    article_number: Optional[str] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка компонентов с фильтрацией"""
    component_repo = ComponentRepository(db)
    filters = {}
    
    if identifier:
        filters["identifier"] = identifier
    if node_id:
        filters["node_id"] = node_id
    if component_type:
        filters["component_type"] = component_type
    if article_number:
        filters["article_number"] = article_number
    
    components = component_repo.get_all(skip=skip, limit=limit, filters=filters)
    return components

@router.get("/{component_id}", response_model=ComponentResponse)
async def get_component(
    component_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение компонента по ID"""
    component_repo = ComponentRepository(db)
    component = component_repo.get_by_id(component_id)
    
    if not component:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Компонент с ID {component_id} не найден"
        )
    
    return component

@router.post("/", response_model=ComponentResponse, status_code=status.HTTP_201_CREATED)
async def create_component(
    component_create: ComponentCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание нового компонента"""
    component_repo = ComponentRepository(db)
    
    # Проверка существования узла
    from app.repositories.node import NodeRepository
    node_repo = NodeRepository(db)
    if not node_repo.get_by_id(component_create.node_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Узел с ID {component_create.node_id} не найден"
        )
    
    # Проверка уникальности идентификатора
    if component_repo.get_by_identifier(component_create.identifier):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Компонент с идентификатором {component_create.identifier} уже существует"
        )
    
    component = component_repo.create(component_create.model_dump())
    return component

@router.put("/{component_id}", response_model=ComponentResponse)
async def update_component(
    component_id: int,
    component_update: ComponentUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление компонента"""
    component_repo = ComponentRepository(db)
    component = component_repo.get_by_id(component_id)
    
    if not component:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Компонент с ID {component_id} не найден"
        )
    
    updated_component = component_repo.update(component_id, component_update.model_dump(exclude_unset=True))
    return updated_component

@router.delete("/{component_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_component(
    component_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление компонента"""
    component_repo = ComponentRepository(db)
    component = component_repo.get_by_id(component_id)
    
    if not component:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Компонент с ID {component_id} не найден"
        )
    
    component_repo.delete(component_id)
    return None