# backend/app/core/database.py (полная замена файла)
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base  # ЕДИНСТВЕННЫЙ источник Base
from sqlalchemy.orm import sessionmaker

load_dotenv()

# ЕДИНСТВЕННЫЙ экземпляр Base для всего проекта
Base = declarative_base()

# Строка подключения с явной кодировкой
DATABASE_URL = "postgresql://postgres:1@localhost:5432/monitoring_db"

engine = create_engine(
    DATABASE_URL,
    connect_args={
        "client_encoding": "utf8",
        "options": "-c client_encoding=utf8"
    },
    pool_pre_ping=True,
    pool_recycle=3600,
    echo=False
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()