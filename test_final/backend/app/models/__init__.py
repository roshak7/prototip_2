# backend/app/models/__init__.py
"""
Инициализация всех моделей в правильном порядке
"""

# Сначала простые модели без зависимостей
from app.models.user import User
from app.models.audit import AuditLog

# Затем основные сущности иерархии
from app.models.product_hierarchy import Section, Cabinet, Node, Component

# Договоры и ЗЗИ
from app.models.contract import Contract, ZZIRecord

# Производственные этапы
from app.models.production_stage import ProductionStage

# Контроль качества
from app.models.quality_control import QualityTest, Defect

# Закупки и склад
from app.models.procurement import ProcurementRecord, WarehouseRecord

# Отгрузка и сервис
from app.models.shipping import ShippingRecord
from app.models.service import ServiceEvent

# Мониторинг показателей
from app.models.monitoring import MonitoringIndicator, IndicatorValue

__all__ = [
    "User",
    "AuditLog",
    "Section",
    "Cabinet",
    "Node",
    "Component",
    "Contract",
    "ZZIRecord",
    "ProductionStage",
    "QualityTest",
    "Defect",
    "ProcurementRecord",
    "WarehouseRecord",
    "ShippingRecord",
    "ServiceEvent",
    "MonitoringIndicator",
    "IndicatorValue",
]