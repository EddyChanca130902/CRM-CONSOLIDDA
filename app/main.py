from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import Base, engine
from app.routers import clientes  # lo crearemos después

# Crear tablas automáticamente (solo en desarrollo)
# En producción usaremos Alembic
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CRM Backend",
    description="CRM hecho con FastAPI + PostgreSQL + Docker",
    version="1.0.0"
)

# CORS (para que el frontend pueda conectarse)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # cambia esto en producción
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers (los iremos añadiendo)
app.include_router(clientes.router, prefix="/api/clientes", tags=["Clientes"])

@app.get("/")
async def root():
    return {"message": "🚀 CRM Backend funcionando correctamente"}