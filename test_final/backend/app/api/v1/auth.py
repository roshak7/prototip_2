# backend/app/api/v1/auth.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta
from typing import Any

from app.core.database import get_db
from app.core.security import (
    create_access_token,
    verify_password,
    get_password_hash,
    decode_access_token
)
from app.models.user import User
from app.schemas.auth import (
    Token,
    UserLogin,
    UserCreate,
    UserResponse
)
from app.repositories.user import UserRepository

router = APIRouter(prefix="/auth", tags=["Аутентификация"])

@router.post("/login", response_model=Token)
async def login(
    user_login: UserLogin,  # ✅ Используем Pydantic модель для JSON
    db: Session = Depends(get_db)
):
    """Вход в систему (принимает JSON)"""
    user_repo = UserRepository(db)
    user = user_repo.get_by_username(user_login.username)
    
    if not user or not verify_password(user_login.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверное имя пользователя или пароль",
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Пользователь неактивен"
        )
    
    # Обновление времени последнего входа
    user_repo.update_last_login(user.id)
    
    access_token = create_access_token(
        data={"sub": user.username}
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_create: UserCreate, db: Session = Depends(get_db)):
    """Регистрация нового пользователя"""
    user_repo = UserRepository(db)
    
    # Проверка существования пользователя
    if user_repo.get_by_username(user_create.username):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Пользователь с таким именем уже существует"
        )
    
    if user_repo.get_by_email(user_create.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Пользователь с таким email уже существует"
        )
    
    # Создание пользователя
    user_data = user_create.model_dump()
    user_data["hashed_password"] = get_password_hash(user_data.pop("password"))
    
    user = user_repo.create(user_data)
    return user

@router.get("/me", response_model=UserResponse)
async def get_current_user(
    token: str = Depends(decode_access_token),
    db: Session = Depends(get_db)
):
    """Получение информации о текущем пользователе"""
    user_repo = UserRepository(db)
    user = user_repo.get_by_username(token.username)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Пользователь не найден"
        )
    
    return user

@router.put("/me", response_model=UserResponse)
async def update_current_user(
    user_update: UserCreate,
    token: str = Depends(decode_access_token),
    db: Session = Depends(get_db)
):
    """Обновление информации о текущем пользователе"""
    user_repo = UserRepository(db)
    user = user_repo.get_by_username(token.username)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Пользователь не найден"
        )
    
    update_data = user_update.model_dump()
    if "password" in update_data:
        update_data["hashed_password"] = get_password_hash(update_data.pop("password"))
    
    updated_user = user_repo.update(user.id, update_data)
    return updated_user