# backend/app/api/v1/quality_control.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.models.quality_control import QualityTest, Defect
from app.schemas.quality_control import (
    QualityTestResponse,
    QualityTestCreate,
    QualityTestUpdate,
    DefectResponse,
    DefectCreate,
    DefectUpdate
)
from app.repositories.quality_control import QualityTestRepository, DefectRepository
from app.core.security import decode_access_token

router = APIRouter(prefix="/quality", tags=["Контроль качества"])

# ========== ИСПЫТАНИЯ ==========
@router.get("/tests/", response_model=List[QualityTestResponse])
async def get_quality_tests(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    cabinet_id: Optional[int] = None,
    test_type: Optional[str] = None,
    result: Optional[bool] = None,
    tester_user_id: Optional[int] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка испытаний с фильтрацией"""
    test_repo = QualityTestRepository(db)
    filters = {}
    
    if cabinet_id:
        filters["cabinet_id"] = cabinet_id
    if test_type:
        filters["test_type"] = test_type
    if result is not None:
        filters["result"] = result
    if tester_user_id:
        filters["tester_user_id"] = tester_user_id
    
    tests = test_repo.get_all(skip=skip, limit=limit, filters=filters)
    return tests

@router.get("/tests/{test_id}", response_model=QualityTestResponse)
async def get_quality_test(
    test_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение испытания по ID"""
    test_repo = QualityTestRepository(db)
    test = test_repo.get_by_id(test_id)
    
    if not test:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Испытание с ID {test_id} не найдено"
        )
    
    return test

@router.post("/tests/", response_model=QualityTestResponse, status_code=status.HTTP_201_CREATED)
async def create_quality_test(
    test_create: QualityTestCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание нового испытания"""
    test_repo = QualityTestRepository(db)
    
    # Проверка существования шкафа
    from app.repositories.cabinet import CabinetRepository
    cabinet_repo = CabinetRepository(db)
    if not cabinet_repo.get_by_id(test_create.cabinet_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Шкаф с ID {test_create.cabinet_id} не найден"
        )
    
    test = test_repo.create(test_create.model_dump())
    return test

@router.put("/tests/{test_id}", response_model=QualityTestResponse)
async def update_quality_test(
    test_id: int,
    test_update: QualityTestUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление испытания"""
    test_repo = QualityTestRepository(db)
    test = test_repo.get_by_id(test_id)
    
    if not test:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Испытание с ID {test_id} не найдено"
        )
    
    updated_test = test_repo.update(test_id, test_update.model_dump(exclude_unset=True))
    return updated_test

@router.delete("/tests/{test_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_quality_test(
    test_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление испытания"""
    test_repo = QualityTestRepository(db)
    test = test_repo.get_by_id(test_id)
    
    if not test:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Испытание с ID {test_id} не найдено"
        )
    
    test_repo.delete(test_id)
    return None

# ========== ДЕФЕКТЫ ==========
@router.get("/defects/", response_model=List[DefectResponse])
async def get_defects(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    quality_test_id: Optional[int] = None,
    defect_severity: Optional[str] = None,
    is_eliminated: Optional[bool] = None,
    responsible_user_id: Optional[int] = None,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение списка дефектов с фильтрацией"""
    defect_repo = DefectRepository(db)
    filters = {}
    
    if quality_test_id:
        filters["quality_test_id"] = quality_test_id
    if defect_severity:
        filters["defect_severity"] = defect_severity
    if is_eliminated is not None:
        filters["is_eliminated"] = is_eliminated
    if responsible_user_id:
        filters["responsible_user_id"] = responsible_user_id
    
    defects = defect_repo.get_all(skip=skip, limit=limit, filters=filters)
    return defects

@router.get("/defects/{defect_id}", response_model=DefectResponse)
async def get_defect(
    defect_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение дефекта по ID"""
    defect_repo = DefectRepository(db)
    defect = defect_repo.get_by_id(defect_id)
    
    if not defect:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Дефект с ID {defect_id} не найден"
        )
    
    return defect

@router.post("/defects/", response_model=DefectResponse, status_code=status.HTTP_201_CREATED)
async def create_defect(
    defect_create: DefectCreate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Создание нового дефекта"""
    defect_repo = DefectRepository(db)
    
    # Проверка существования испытания
    test_repo = QualityTestRepository(db)
    if not test_repo.get_by_id(defect_create.quality_test_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Испытание с ID {defect_create.quality_test_id} не найдено"
        )
    
    defect = defect_repo.create(defect_create.model_dump())
    return defect

@router.put("/defects/{defect_id}", response_model=DefectResponse)
async def update_defect(
    defect_id: int,
    defect_update: DefectUpdate,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Обновление дефекта"""
    defect_repo = DefectRepository(db)
    defect = defect_repo.get_by_id(defect_id)
    
    if not defect:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Дефект с ID {defect_id} не найден"
        )
    
    updated_defect = defect_repo.update(defect_id, defect_update.model_dump(exclude_unset=True))
    return updated_defect

@router.delete("/defects/{defect_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_defect(
    defect_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Удаление дефекта"""
    defect_repo = DefectRepository(db)
    defect = defect_repo.get_by_id(defect_id)
    
    if not defect:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Дефект с ID {defect_id} не найден"
        )
    
    defect_repo.delete(defect_id)
    return None

# ========== СПЕЦИАЛИЗИРОВАННЫЕ ЭНДПОИНТЫ ==========
@router.get("/tests/cabinet/{cabinet_id}", response_model=List[QualityTestResponse])
async def get_tests_by_cabinet(
    cabinet_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение всех испытаний для конкретного шкафа"""
    test_repo = QualityTestRepository(db)
    tests = test_repo.get_by_cabinet_id(cabinet_id)
    return tests

@router.get("/defects/test/{test_id}", response_model=List[DefectResponse])
async def get_defects_by_test(
    test_id: int,
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение всех дефектов для конкретного испытания"""
    defect_repo = DefectRepository(db)
    defects = defect_repo.get_by_quality_test_id(test_id)
    return defects

@router.get("/defects/uneliminated", response_model=List[DefectResponse])
async def get_uneliminated_defects(
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение неустранённых дефектов"""
    defect_repo = DefectRepository(db)
    defects = defect_repo.get_uneliminated_defects()
    return defects

@router.get("/tests/failed", response_model=List[QualityTestResponse])
async def get_failed_tests(
    db: Session = Depends(get_db),
    token: str = Depends(decode_access_token)
):
    """Получение неудачных испытаний"""
    test_repo = QualityTestRepository(db)
    tests = test_repo.get_failed_tests()
    return tests