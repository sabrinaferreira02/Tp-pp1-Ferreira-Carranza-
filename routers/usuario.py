from typing import Annotated 
from fastapi import APIRouter, Body, HTTPException, Path , Query 
from pydantic import BaseModel, Field 

router = APIRouter(prefix="/users")

db_usuarios = []

class Usuario(BaseModel):
    username: str = Field(min_length=5)
    edad: int = Field(ge=18)

@router.post("/")
def registrar_usuario(
    usuario: Annotated[Usuario, Body()]):
    for u in db_usuarios:
        if u.username == usuario.username:
            raise HTTPException(
                status_code=400,
                detail= "el usuario ya existe"
            )
    db_usuarios.append(usuario)

    return{
        "mensaje": "Usuario registrado",
        "usuario" : usuario 
    }
@router.get("/{user_id}")
def buscar_usuario(
    user_id: Annotated[int, Path(gt=0)],
    categoria: Annotated[str, Query(min_length=3)] = "general"
):
    if user_id >= len(db_usuarios):
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )
    return{
        "usuario": db_usuarios[user_id],
        "categoria": categoria
    }