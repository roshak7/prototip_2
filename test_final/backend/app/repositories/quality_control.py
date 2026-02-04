# backend/app/repositories/quality_control.py
from sqlalchemy.orm import Session
from typing import Optional, List
from .base import BaseRepository
from app.models.quality_control import QualityTest, TestType, Defect, DefectSeverity

class QualityTestRepository(BaseRepository[QualityTest]):
    """Репозиторий для работы с испытаниями качества"""
    
    def __init__(self, db: Session):
        super().__init__(db, QualityTest)
    
    def get_by_cabinet_id(self, cabinet_id: int) -> List[QualityTest]:
        """Получение испытаний по ID шкафа"""
        return self.db.query(QualityTest).filter(
            QualityTest.cabinet_id == cabinet_id
        ).order_by(QualityTest.test_date.desc()).all()
    
    def get_by_test_type(self, test_type: TestType) -> List[QualityTest]:
        """Получение испытаний по типу"""
        return self.db.query(QualityTest).filter(
            QualityTest.test_type == test_type
        ).all()
    
    def get_by_result(self, result: bool) -> List[QualityTest]:
        """Получение испытаний по результату"""
        return self.db.query(QualityTest).filter(
            QualityTest.result == result
        ).all()
    
    def get_failed_tests(self) -> List[QualityTest]:
        """Получение неудачных испытаний"""
        return self.db.query(QualityTest).filter(
            QualityTest.result == False
        ).all()
    
    def get_tests_by_tester(self, tester_user_id: int) -> List[QualityTest]:
        """Получение испытаний по исполнителю"""
        return self.db.query(QualityTest).filter(
            QualityTest.tester_user_id == tester_user_id
        ).all()

class DefectRepository(BaseRepository[Defect]):
    """Репозиторий для работы с дефектами"""
    
    def __init__(self, db: Session):
        super().__init__(db, Defect)
    
    def get_by_quality_test_id(self, quality_test_id: int) -> List[Defect]:
        """Получение дефектов по ID испытания"""
        return self.db.query(Defect).filter(
            Defect.quality_test_id == quality_test_id
        ).all()
    
    def get_by_severity(self, severity: DefectSeverity) -> List[Defect]:
        """Получение дефектов по критичности"""
        return self.db.query(Defect).filter(
            Defect.defect_severity == severity
        ).all()
    
    def get_uneliminated_defects(self) -> List[Defect]:
        """Получение неустранённых дефектов"""
        return self.db.query(Defect).filter(
            Defect.is_eliminated == False
        ).all()
    
    def get_defects_by_responsible(self, user_id: int) -> List[Defect]:
        """Получение дефектов по ответственному за устранение"""
        return self.db.query(Defect).filter(
            Defect.responsible_user_id == user_id
        ).all()