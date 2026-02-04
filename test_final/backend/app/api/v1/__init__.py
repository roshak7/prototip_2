# backend/app/api/v1/__init__.py
"""
API версии 1 - минимальная рабочая конфигурация
"""

from .auth import router as auth_router
from .sections import router as sections_router
from .cabinets import router as cabinets_router
from .nodes import router as nodes_router
from .components import router as components_router
from .contracts import router as contracts_router

__all__ = [
    "auth_router",
    "sections_router",
    "cabinets_router",
    "nodes_router",
    "components_router",
    "contracts_router",
]