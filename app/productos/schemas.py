
from typing import Annotated
from pydantic import BaseModel , Field
 

class Producto(BaseModel):
    nombre: str
    precio: Annotated[float, Field(gt=0)]

#Este modelo Producto asegura que:
#Todo producto tenga un nombre en texto.
#El precio sea positivo (no se permiten valores negativos ni cero),esto es fundamental para mantener la integridad de los datos 