from fastapi.testclient import TestClient
from unittest.mock import patch
from main import app

client = TestClient(app)

@patch("app.routers.auth_router.buscar_usuario_cliente_service")
@patch("app.routers.auth_router.verify_password")
@patch("app.routers.auth_router.cliente_usuario_bd")
def test_login_success(mock_cliente_usuario_bd, mock_verify, mock_search):
    # Mock user found in DB
    mock_search.return_value = {"username": "testuser"}
    # Mock password verification success
    mock_verify.return_value = True
    # Mock helper to return user dict with password
    mock_cliente_usuario_bd.return_value = {
        "username": "testuser",
        "password": "hashedpassword"
    }
    
    response = client.post(
        "/auth/login",
        data={"username": "testuser", "password": "password"}
    )
    
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"

@patch("app.routers.auth_router.buscar_usuario_cliente_service")
def test_login_user_not_found(mock_search):
    mock_search.return_value = None
    
    response = client.post(
        "/auth/login",
        data={"username": "unknown", "password": "password"}
    )
    
    assert response.status_code == 404
    assert response.json()["detail"] == "El usuario es incorrecto"

@patch("app.routers.auth_router.buscar_usuario_cliente_service")
@patch("app.routers.auth_router.verify_password")
@patch("app.routers.auth_router.cliente_usuario_bd")
def test_login_wrong_password(mock_cliente_usuario_bd, mock_verify, mock_search):
    mock_search.return_value = {"username": "testuser"}
    mock_verify.return_value = False
    mock_cliente_usuario_bd.return_value = {
        "username": "testuser",
        "password": "hashedpassword"
    }
    
    response = client.post(
        "/auth/login",
        data={"username": "testuser", "password": "wrongpassword"}
    )
    
    assert response.status_code == 404
    assert response.json()["detail"] == "La contraseña es incorrecta"
