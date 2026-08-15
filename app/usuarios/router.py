from fastapi import APIRouter,HTTPException, Body, Path , Query 
from pydantic import BaseModel, Field
from typing import Annotated
from app.database import db_usuarios


router = APIRouter(prefix="/users", tags= ["Usuarios"])

class UserModel(BaseModel):
    username:str=  Field(min_length=5)
    edad : int = Field(ge=18)



@router.post ("/registro", status_code=201)
async def crear_usuario (usuario: Annotated [UserModel, Body()]):
    for c in db_usuarios:
        if c.username == usuario.username:
            raise HTTPException(
                status_code=400,
                detail="El usuario ya existe"
            )


    db_usuarios.append(usuario)
    return{ "mensaje" : "Usuario agregado", "usuario": usuario  }

@router.get("/{usuario_id}")
async def obtener_usuario(
    usuario_id: Annotated[int, Path (gt=0)],
    categoria : Annotated[str, Query(min_length=3)]
):
    indice = usuario_id - 1
    if indice >= len(db_usuarios) or indice < 0:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    usuario= db_usuarios[indice]
    return{
        "message": "Usuario encontrado",
        "usuario": usuario
    }

# Este router maneja usuarios con dos endpoints:
#POST que crea un usuario nuevo, validando nombre y edad, y evitando duplicados.
#GET que obtiene un usuario por ID, validando que exista y que la categoría tenga al menos 3 caracteres.