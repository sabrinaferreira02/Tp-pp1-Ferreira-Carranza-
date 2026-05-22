from fastapi import FastAPI, Depends
from routers.usuario import router as usuario_router
from routers.productos import router as productos_routers
from dependencias import verify_api_token 

app = FastAPI()
app.include_router(usuario_router)
app.include_router(
    productos_routers,
    dependencies=[Depends(verify_api_token)]
)
