from fastapi import FastAPI
from app.routes.productos import router as productos_router

app = FastAPI()

app.include_router(productos_router)

@app.get("/")
def root():
    return {"mensaje": "Sistema de Ventas activo"}
