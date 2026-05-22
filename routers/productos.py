from typing import Annotated 
from fastapi import APIRouter, Depends
from pydantic import BaseModel

from dependencias import verify_api_token
router = APIRouter(prefix="/products")
db_productos = []

class Producto(BaseModel):
    nombre: str
    precio: float 

@router.post("/")
def agregar_producto(
    producto : Producto,
    token: Annotated[str, Depends(verify_api_token)]
):
    db_productos.append(producto)
    return{
        "mensaje" : "Producto agregado",
        "producto": producto 
    }
@router.get("/")
def listar_productos():
    return db_productos