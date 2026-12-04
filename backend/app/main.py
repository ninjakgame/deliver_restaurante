import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routers import auth, catalog, orders, delivery

app = FastAPI(
    title="Plataforma de Delivery API",
    version="0.1.0",
    description="Protótipo acadêmico de plataforma de delivery.",
)

allowed_origins = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Cria as tabelas ao iniciar. Para produção robusta, recomenda-se Alembic/migrations.
@app.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)

for router in (auth.router, catalog.router, orders.router, delivery.router):
    app.include_router(router)

@app.get("/")
def root():
    return {"service": "delivery-api", "docs": "/docs", "health": "/health"}

@app.get("/health")
def health():
    return {"status": "ok", "service": "delivery-api"}
