from fastapi.testclient import TestClient
from unittest.mock import patch
from main import app
from app.routers.auth_router import current_cliente
from app.db.models.cliente_model import ClienteUsuario

# Mock authenticated user
mock_user = ClienteUsuario(
    id="65f1a2b3c4d5e6f7a8b9c0d1",
    nombre="Test",
    apellido="User",
    email="test@example.com",
    usuario={
        "username": "testuser",
        "password": "hashedpassword",
        "enabled": True
    }
)

def override_current_cliente():
    return mock_user

app.dependency_overrides[current_cliente] = override_current_cliente

client = TestClient(app)

@patch("app.routers.clientes_router.listar_clientes_service")
def test_listar_clientes(mock_service):
    mock_service.return_value = [{"nombre": "Cliente 1"}]
    response = client.get("/clientes/")
    assert response.status_code == 200
    assert response.json() == [{"nombre": "Cliente 1"}]

@patch("app.routers.clientes_router.buscar_cliente_bd_service")
@patch("app.routers.clientes_router.regisrar_cliente_service")
def test_registrar_cliente(mock_register, mock_search):
    # Mock search to return None (client not found)
    mock_search.return_value = {}
    
    cliente_data = {
        "nombre": "Nuevo",
        "apellido": "Cliente",
        "email": "nuevo@example.com",
        "usuario": {
            "username": "nuevo",
            "password": "password",
            "enabled": True
        }
    }
    
    response = client.post("/clientes/", json=cliente_data)
    assert response.status_code == 200
    assert response.json() == {"message": "Se registro correctamente el usuario"}

@patch("app.routers.clientes_router.actualizar_cliente_service")
def test_actualizar_cliente(mock_update):
    cliente_data = {
        "id": "65f1a2b3c4d5e6f7a8b9c0d1",
        "nombre": "Actualizado",
        "apellido": "Cliente",
        "email": "actualizado@example.com",
        "usuario": {
            "username": "actualizado",
            "password": "password",
            "enabled": True
        }
    }
    response = client.put("/clientes/", json=cliente_data)
    assert response.status_code == 200
    assert response.json() == {"message": "Se actualizó el cliente."}

@patch("app.routers.clientes_router.eliminar_cliente_service")
def test_eliminar_cliente(mock_delete):
    mock_delete.return_value = True
    response = client.delete("/clientes/65f1a2b3c4d5e6f7a8b9c0d1")
    assert response.status_code == 200
    assert response.json() == {"message": "Se eliminó el cliente."}

@patch("app.routers.clientes_router.eliminar_cliente_service")
def test_eliminar_cliente_not_found(mock_delete):
    mock_delete.return_value = None
    response = client.delete("/clientes/65f1a2b3c4d5e6f7a8b9c0d1")
    assert response.status_code == 404
    assert response.json() == {"detail": "El cliente no existe."}
