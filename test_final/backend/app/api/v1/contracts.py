# backend/app/api/v1/contracts.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from app.core.database import get_db
from app.models.contract import Contract, ZZIRecord
from app.schemas.contract import (
    ContractResponse,
    ContractCreate,
    ContractUpdate,
    ZZIRecordResponse,
    ZZIRecordCreate,
    ZZIRecordUpdate
)
from app.repositories.contract import ContractRepository, ZZIRepository
from app.core.security import decode_access_token

router = APIRouter(prefix="/contracts", tags=["Договоры"])

# ========== ДОГОВОРЫ ==========
@router.get("/", response_model=List[ContractResponse])
async def get_contracts(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    contract_number: Optional[str] = None,
    customer_name: Optional[str] = None,
    section_id: Optional[int] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка договоров с фильтрацией"""
    contract_repo = ContractRepository(db)
    filters = {}
    
    if contract_number:
        filters["contract_number"] = contract_number
    if customer_name:
        filters["customer_name"] = customer_name
    if section_id:
        filters["section_id"] = section_id
    
    contracts = contract_repo.get_all(skip=skip, limit=limit, filters=filters)
    return contracts

@router.get("/{contract_id}", response_model=ContractResponse)
async def get_contract(
    contract_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение договора по ID"""
    contract_repo = ContractRepository(db)
    contract = contract_repo.get_by_id(contract_id)
    
    if not contract:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Договор с ID {contract_id} не найден"
        )
    
    return contract

@router.post("/", response_model=ContractResponse, status_code=status.HTTP_201_CREATED)
async def create_contract(
    contract_create: ContractCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание нового договора"""
    contract_repo = ContractRepository(db)
    
    # Проверка существования секции
    from app.repositories.section import SectionRepository
    section_repo = SectionRepository(db)
    if not section_repo.get_by_id(contract_create.section_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Секция с ID {contract_create.section_id} не найдена"
        )
    
    # Проверка уникальности номера договора
    if contract_repo.get_by_contract_number(contract_create.contract_number):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Договор с номером {contract_create.contract_number} уже существует"
        )
    
    contract = contract_repo.create(contract_create.model_dump())
    return contract

@router.put("/{contract_id}", response_model=ContractResponse)
async def update_contract(
    contract_id: int,
    contract_update: ContractUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление договора"""
    contract_repo = ContractRepository(db)
    contract = contract_repo.get_by_id(contract_id)
    
    if not contract:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Договор с ID {contract_id} не найден"
        )
    
    updated_contract = contract_repo.update(contract_id, contract_update.model_dump(exclude_unset=True))
    return updated_contract

@router.delete("/{contract_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_contract(
    contract_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление договора"""
    contract_repo = ContractRepository(db)
    contract = contract_repo.get_by_id(contract_id)
    
    if not contract:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Договор с ID {contract_id} не найден"
        )
    
    contract_repo.delete(contract_id)
    return None

# ========== ЗЗИ ==========
@router.get("/zzi/", response_model=List[ZZIRecordResponse])
async def get_zzi_records(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    zzi_cipher: Optional[str] = None,
    contract_id: Optional[int] = None,
    zzi_status: Optional[str] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка ЗЗИ с фильтрацией"""
    zzi_repo = ZZIRepository(db)
    filters = {}
    
    if zzi_cipher:
        filters["zzi_cipher"] = zzi_cipher
    if contract_id:
        filters["contract_id"] = contract_id
    if zzi_status:
        filters["zzi_status"] = zzi_status
    
    zzi_records = zzi_repo.get_all(skip=skip, limit=limit, filters=filters)
    return zzi_records

@router.get("/zzi/{zzi_id}", response_model=ZZIRecordResponse)
async def get_zzi_record(
    zzi_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение ЗЗИ по ID"""
    zzi_repo = ZZIRepository(db)
    zzi = zzi_repo.get_by_id(zzi_id)
    
    if not zzi:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"ЗЗИ с ID {zzi_id} не найдено"
        )
    
    return zzi

@router.post("/zzi/", response_model=ZZIRecordResponse, status_code=status.HTTP_201_CREATED)
async def create_zzi_record(
    zzi_create: ZZIRecordCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание новой записи ЗЗИ"""
    zzi_repo = ZZIRepository(db)
    
    # Проверка существования договора
    contract_repo = ContractRepository(db)
    if not contract_repo.get_by_id(zzi_create.contract_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Договор с ID {zzi_create.contract_id} не найден"
        )
    
    zzi = zzi_repo.create(zzi_create.model_dump())
    return zzi

@router.put("/zzi/{zzi_id}", response_model=ZZIRecordResponse)
async def update_zzi_record(
    zzi_id: int,
    zzi_update: ZZIRecordUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление ЗЗИ"""
    zzi_repo = ZZIRepository(db)
    zzi = zzi_repo.get_by_id(zzi_id)
    
    if not zzi:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"ЗЗИ с ID {zzi_id} не найдено"
        )
    
    updated_zzi = zzi_repo.update(zzi_id, zzi_update.model_dump(exclude_unset=True))
    return updated_zzi

@router.delete("/zzi/{zzi_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_zzi_record(
    zzi_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление ЗЗИ"""
    zzi_repo = ZZIRepository(db)
    zzi = zzi_repo.get_by_id(zzi_id)
    
    if not zzi:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"ЗЗИ с ID {zzi_id} не найдено"
        )
    
    zzi_repo.delete(zzi_id)
    return None