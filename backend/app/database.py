import os
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = os.getenv("DATABASE_URL", "").strip()

if DATABASE_URL:
    if not DATABASE_URL.startswith(("mysql+pymysql://", "mysql://")):
        raise RuntimeError("Este projeto exige MySQL. DATABASE_URL deve usar mysql+pymysql://.")
    connection_url = DATABASE_URL
else:
    required = ["MYSQL_HOST", "MYSQL_DATABASE", "MYSQL_USER", "MYSQL_PASSWORD"]
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError("Variáveis MySQL ausentes: " + ", ".join(missing))
    connection_url = URL.create(
        drivername="mysql+pymysql",
        username=os.environ["MYSQL_USER"],
        password=os.environ["MYSQL_PASSWORD"],
        host=os.environ["MYSQL_HOST"],
        port=int(os.getenv("MYSQL_PORT", "3306")),
        database=os.environ["MYSQL_DATABASE"],
        query={"charset": "utf8mb4"},
    )

engine = create_engine(
    connection_url,
    pool_pre_ping=True,
    pool_recycle=280,
    connect_args={"connect_timeout": 20},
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
