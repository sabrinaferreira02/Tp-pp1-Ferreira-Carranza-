from fastapi import FastAPI, Depends , FastAPI

from app.productos import router as productos_routers
from app.productos.dependencias import verify_api_token 
from app.usuarios import router as usuario_router


app = FastAPI(title = "TP2 - Pruebas automatizadas", )

@app.get("/")
async def root():
    return {"message":"codigo funcionando correctamente"}


app.include_router(usuario_router.router)
app.include_router(
    productos_routers.router,
    dependencies=[Depends(verify_api_token)],
)

#este archivo Crea la aplicación FastAPI,define un endpoint,
# conecta los routers de usuarios y productos y Aplica seguridad (token obligatorio) a todas las rutas de productos



