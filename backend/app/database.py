import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = os.getenv("DATABASE_URL", "").strip()
if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL não configurada. Informe a URL de conexão MySQL no ambiente."
    )
if not DATABASE_URL.startswith(("mysql+pymysql://", "mysql://")):
    raise RuntimeError(
        "Este projeto exige MySQL. Use DATABASE_URL no formato "
        "mysql+pymysql://usuario:senha@host:3306/nome_do_banco"
    )

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=280,
    connect_args={"connect_timeout": 15},
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
