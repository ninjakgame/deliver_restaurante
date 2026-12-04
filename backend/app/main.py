from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routers import auth, catalog, orders, delivery

Base.metadata.create_all(bind=engine)
app=FastAPI(title="Plataforma de Delivery API",version="0.1.0",description="Protótipo acadêmico baseado na documentação AV2.")
app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:5173","http://127.0.0.1:5173"],allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
for router in (auth.router,catalog.router,orders.router,delivery.router): app.include_router(router)
@app.get("/health")
def health(): return {"status":"ok","service":"delivery-api"}
