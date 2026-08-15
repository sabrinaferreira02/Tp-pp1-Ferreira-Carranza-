import pytest 
from fastapi.testclient import TestClient
from app.main import app
from app.database import db_usuarios, db_productos

client = TestClient(app)

token_valido = "nivel-intermedio-2026"

@pytest.fixture(autouse=True)
def limpiar_base_de_datos():
    db_usuarios.clear()
    db_productos.clear()
    yield
    db_usuarios.clear()
    db_productos.clear()


class TestUsuarios: 

 def test_usuarios_registro_exitoso(self): 
    db_usuarios.clear()  # Limpiar la base de datos antes del test

    payload = {
        "username": "sabri_dev",
        "edad": 21
    }

    response = client.post("/users/", json=payload)
    assert response.status_code == 201
    assert response.json() ["usuario"] ["username"] == "sabri_dev"

    def test_crear_usuario_esquema_no_valido(self):
        db_usuarios.clear() 
        
        payload = {
            "username": "tomi_dev",
            "edad": 23
        } # Limpiar la base de datos antes del test


        response = client.post("/users/", json=payload)
        assert response.status_code == 422


def test_usuario_duplicado():
    db_usuarios.clear()

    payload = {
        "username": "tomi_dev",
        "edad": 23
    }
    client.post("/users/registro", json=payload)

    response = client.post("/users/registro", json=payload)

    assert response.status_code == 400


    def test_crear_producto_token_valido():
        db_productos.clear()

        payload = {
            "nombre": "teclado",
            "precio": 30000
        }
    
        response = client.post("/products/" , params={"token": "nivel-intermedio-2026"}, json=payload)
        assert response.status_code == 201

def test_busqueda_usuario_inexistente():
    db_usuarios.clear()

    response = client.get("/users/111", params={"categoria": "general"})

    assert response.status_code == 404

def test_usuario_id_invalido():
    response = client.get("/users/0", params={"categoria": "general"})

    assert response.status_code == 422


def test_producto_token_incorrecto():
    payload = {
        "nombre": "Teclado",
        "precio": 15000
    }

    response = client.post("/products/agregar?token=incorrecto", json=payload)

    assert response.status_code == 401



#Este codigo crea test de pruebas de :Usuarios: duplicados, inexistentes, IDs inválidos ... Productos: creación con token válido e inválido.
#Con estas pruebas, tu API queda protegida contra errores comunes y validada en sus reglas de negocio.





