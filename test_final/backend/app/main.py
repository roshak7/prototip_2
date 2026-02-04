# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import (
    auth_router,
    sections_router,
    cabinets_router,
    nodes_router,
    components_router,
    contracts_router,
)

def create_app():
    app = FastAPI(
        title="Система мониторинга ЭТП",
        description="Информационная система мониторинга жизненного цикла электротехнической продукции",
        version="1.0.0",
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json"
    )
    
    # CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Подключение ТОЛЬКО рабочих роутеров
    app.include_router(auth_router, prefix="/api/v1")
    app.include_router(sections_router, prefix="/api/v1")
    app.include_router(cabinets_router, prefix="/api/v1")
    app.include_router(nodes_router, prefix="/api/v1")
    app.include_router(components_router, prefix="/api/v1")
    app.include_router(contracts_router, prefix="/api/v1")
    
    @app.get("/")
    async def root():
        return {
            "message": "Система мониторинга ЭТП",
            "version": "1.0.0",
            "docs": "/api/docs",
            "status": "ok"
        }
    
    @app.get("/api/health")
    async def health_check():
        return {"status": "ok"}
    
    return app

app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)