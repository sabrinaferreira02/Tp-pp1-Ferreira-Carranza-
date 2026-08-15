from fastapi import APIRouter, Depends, Body
from pydantic import BaseModel 
from typing import Annotated 
from .dependencias import verify_api_token
from app.database import db_productos

router = APIRouter(prefix="/products")

class ProductoModel(BaseModel):
    nombre: str
    precio: float 

@router.post("/agregar", status_code=201)
async def agregar_producto(
    producto: Annotated[ProductoModel, Body()],
    token: Annotated[str, Depends(verify_api_token)]
):
    db_productos.append(producto)
    return {
        "mensaje": "Producto agregado",
          "producto": producto
          }

@router.get("/listar")
async def listar_productos():
    return db_productos



#Este archivo implementa un mini CRUD de productos:

#Agrega productos y requiere un token válido , un cuerpo con nombre y precio.

#Lista productos,devuelve todos los productos guardados.