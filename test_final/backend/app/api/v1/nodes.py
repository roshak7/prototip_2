# backend/app/api/v1/nodes.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.models.product_hierarchy import Node
from app.schemas.product_hierarchy import (
    NodeResponse,
    NodeCreate,
    NodeUpdate
)
from app.repositories.node import NodeRepository
from app.core.security import decode_access_token

router = APIRouter(prefix="/nodes", tags=["Узлы"])

@router.get("/", response_model=List[NodeResponse])
async def get_nodes(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    identifier: Optional[str] = None,
    cabinet_id: Optional[int] = None,
    node_type: Optional[str] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка узлов с фильтрацией"""
    node_repo = NodeRepository(db)
    filters = {}
    
    if identifier:
        filters["identifier"] = identifier
    if cabinet_id:
        filters["cabinet_id"] = cabinet_id
    if node_type:
        filters["node_type"] = node_type
    
    nodes = node_repo.get_all(skip=skip, limit=limit, filters=filters)
    return nodes

@router.get("/{node_id}", response_model=NodeResponse)
async def get_node(
    node_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение узла по ID"""
    node_repo = NodeRepository(db)
    node = node_repo.get_by_id(node_id)
    
    if not node:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Узел с ID {node_id} не найден"
        )
    
    return node

@router.post("/", response_model=NodeResponse, status_code=status.HTTP_201_CREATED)
async def create_node(
    node_create: NodeCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание нового узла"""
    node_repo = NodeRepository(db)
    
    # Проверка существования шкафа
    from app.repositories.cabinet import CabinetRepository
    cabinet_repo = CabinetRepository(db)
    if not cabinet_repo.get_by_id(node_create.cabinet_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Шкаф с ID {node_create.cabinet_id} не найден"
        )
    
    # Проверка уникальности идентификатора
    if node_repo.get_by_identifier(node_create.identifier):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Узел с идентификатором {node_create.identifier} уже существует"
        )
    
    node = node_repo.create(node_create.model_dump())
    return node

@router.put("/{node_id}", response_model=NodeResponse)
async def update_node(
    node_id: int,
    node_update: NodeUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление узла"""
    node_repo = NodeRepository(db)
    node = node_repo.get_by_id(node_id)
    
    if not node:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Узел с ID {node_id} не найден"
        )
    
    updated_node = node_repo.update(node_id, node_update.model_dump(exclude_unset=True))
    return updated_node

@router.delete("/{node_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_node(
    node_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление узла"""
    node_repo = NodeRepository(db)
    node = node_repo.get_by_id(node_id)
    
    if not node:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Узел с ID {node_id} не найден"
        )
    
    node_repo.delete(node_id)
    return None