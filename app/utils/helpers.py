from app.db.models.cliente_model import ClienteUsuario,ClienteBase
from fastapi.exceptions import HTTPException
from fastapi import status
from app.services.clientes_service import buscar_usuario_cliente_service


def cliente_usuario_bd(cliente):
    dict_cliente = dict(ClienteUsuario(**cliente))
    return dict_cliente["usuario"]

def cliente_bd(username):
    usuario = buscar_usuario_cliente_service(username)
    
    if not usuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="El usuario es incorrecto")
    
    return ClienteBase(**usuario)