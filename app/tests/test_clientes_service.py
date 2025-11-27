from unittest.mock import MagicMock, patch
from app.services.clientes_service import (
    listar_clientes_service,
    buscar_cliente_bd_service,
    regisrar_cliente_service,
    actualizar_cliente_service,
    eliminar_cliente_service,
    buscar_usuario_cliente_service
)
from app.db.models.cliente_model import ClienteUsuario, ClienteBase
from bson import ObjectId

# Mock data
mock_cliente_data = {
    "_id": ObjectId("65f1a2b3c4d5e6f7a8b9c0d1"),
    "nombre": "Juan",
    "apellido": "Perez",
    "edad": 30,
    "email": "juan@example.com",
    "enabled": True,
    "usuario": {
        "username": "juanp",
        "password": "hashed_password",
        "enabled": True
    }
}

@patch("app.services.clientes_service.repository_cliente")
def test_listar_clientes_service(mock_repo):
    mock_repo.listar_clientes_repository.return_value = [mock_cliente_data]
    result = listar_clientes_service()
    assert len(result) == 1
    assert result[0]["nombre"] == "Juan"

@patch("app.services.clientes_service.repository_cliente")
def test_buscar_cliente_bd_service(mock_repo):
    mock_repo.buscar_cliente_bd_repository.return_value = mock_cliente_data
    result = buscar_cliente_bd_service("email", "juan@example.com")
    assert result["email"] == "juan@example.com"

@patch("app.services.clientes_service.repository_cliente")
@patch("app.services.clientes_service.hash_password")
def test_regisrar_cliente_service(mock_hash, mock_repo):
    mock_hash.return_value = "new_hashed_password"
    mock_repo.registrar_cliente_repository.return_value = ObjectId("65f1a2b3c4d5e6f7a8b9c0d1")
    
    cliente_input = {
        "id": "temp_id",
        "nombre": "Maria",
        "apellido": "Gomez",
        "email": "maria@example.com",
        "usuario": {
            "username": "mariag",
            "password": "password123",
            "enabled": True
        }
    }
    
    result = regisrar_cliente_service(cliente_input)
    
    assert result == ObjectId("65f1a2b3c4d5e6f7a8b9c0d1")
    mock_repo.registrar_cliente_repository.assert_called_once()
    # Verify password was hashed
    _, kwargs = mock_repo.registrar_cliente_repository.call_args
    assert kwargs["cliente"]["usuario"]["password"] == "new_hashed_password"

@patch("app.services.clientes_service.repository_cliente")
def test_actualizar_cliente_service(mock_repo):
    mock_repo.actualizar_cliente_repository.return_value = mock_cliente_data
    
    cliente_update = MagicMock()
    cliente_update.id = "65f1a2b3c4d5e6f7a8b9c0d1"
    # Simulate dict conversion
    with patch("app.services.clientes_service.dict", side_effect=lambda x: {"id": "65f1a2b3c4d5e6f7a8b9c0d1", "nombre": "Juan Updated"}):
        result = actualizar_cliente_service(cliente_update)
    
    mock_repo.actualizar_cliente_repository.assert_called_once()

@patch("app.services.clientes_service.repository_cliente")
def test_eliminar_cliente_service(mock_repo):
    mock_repo.eliminar_cliente_repository.return_value = mock_cliente_data
    result = eliminar_cliente_service("65f1a2b3c4d5e6f7a8b9c0d1")
    mock_repo.eliminar_cliente_repository.assert_called_once_with(id=ObjectId("65f1a2b3c4d5e6f7a8b9c0d1"))

@patch("app.services.clientes_service.repository_cliente")
def test_buscar_usuario_cliente_service(mock_repo):
    mock_repo.buscar_usuario_cliente_repository.return_value = mock_cliente_data
    result = buscar_usuario_cliente_service("juanp")
    assert result == mock_cliente_data
