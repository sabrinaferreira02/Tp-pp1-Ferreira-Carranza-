from typing import Annotated 
from fastapi import Query, HTTPException

def verify_api_token(token: Annotated[str, Query()]):
    if token != "nivel-intermedio-2026":
        raise HTTPException(status_code=401, detail="Token invalido o no autorizado")
    
                    