from typing import Annotated
from pydantic import BaseModel, Field 

class UsuarioSchema(BaseModel):
    username: Annotated[str, Field(min_length=5)]
    edad: Annotated[int, Field(ge=18)]

#Este modelo UsuarioSchema asegura que el nombre de usuario tenga un mínimo de 5 caracteres,la edad sea de al menos 18 años.
#Es una forma de garantizar que los datos de usuario sean válidos antes de guardarlos o procesarlos en tu API.