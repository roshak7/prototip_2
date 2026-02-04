# backend/app/repositories/user.py
from typing import Optional, List
from sqlalchemy.orm import Session
from .base import BaseRepository
from app.models.user import User
from datetime import datetime

class UserRepository(BaseRepository[User]):
    """Репозиторий для работы с пользователями"""
    
    def __init__(self, db: Session):
        super().__init__(db, User)
    
    def get_by_username(self, username: str) -> Optional[User]:
        """Получение пользователя по имени"""
        return self.db.query(User).filter(User.username == username).first()
    
    def get_by_email(self, email: str) -> Optional[User]:
        """Получение пользователя по email"""
        return self.db.query(User).filter(User.email == email).first()
    
    def get_by_role(self, role: str) -> list[User]:
        """Получение пользователей по роли"""
        return self.db.query(User).filter(User.role == role).all()
    
    def update_last_login(self, user_id: int) -> bool:
        """Обновление времени последнего входа"""
        user = self.get_by_id(user_id)
        if not user:
            return False
        
        user.last_login = datetime.utcnow()
        self.db.commit()
        return True
    
    def get_active_users(self) -> list[User]:
        """Получение активных пользователей"""
        return self.db.query(User).filter(User.is_active == True).all()