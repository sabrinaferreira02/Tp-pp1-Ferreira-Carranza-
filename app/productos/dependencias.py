from fastapi import Query, HTTPException, status
from typing import Annotated 

def verify_api_token(
        token: Annotated[str, Query(description = "Token de seguridad para acceder al recurso " )]
):
    #verifica si el token recibido es distinto al valor esperado
    if token != "nivel-intermedio-2026":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token de seguridad inválido"
        )
    return token


#Este codigo implementa una funcion de seguridad en FastAPI que verifica si el token de seguridad es invalido .