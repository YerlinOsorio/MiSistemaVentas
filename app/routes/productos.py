from fastapi import APIRouter
from app.models.producto import Producto
from app.services.producto_service import aplicar_descuento

router = APIRouter()

@router.post("/productos")
def crear_producto(producto: Producto):
    precio_con_descuento = aplicar_descuento(producto.precio)
    return {
        "nombre": producto.nombre,
        "precio_original": producto.precio,
        "precio_con_descuento": precio_con_descuento
    }
