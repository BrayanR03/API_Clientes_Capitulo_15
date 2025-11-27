from fastapi import APIRouter
from fastapi import status
from fastapi import HTTPException
from app.services.clientes_service import *
from app.db.models.cliente_model import ClienteBase,ClienteUsuario

from app.routers.auth_router import current_cliente
from fastapi import Depends

router_cliente = APIRouter(
    prefix="/clientes",
    tags={"clientes"},
    responses={404:{"message":"Ruta no encontrada"}},
    dependencies=[Depends(current_cliente)]
)

def buscar_cliente(campo_bd:str,valor_bd):
    try:
        return ClienteUsuario(**buscar_cliente_bd_service(campo_bd,valor_bd))
    except:
        return {"message":"EL Cliente No esta Registrado"}

@router_cliente.get("/")
async def listar_clientes():
    return listar_clientes_service()

@router_cliente.post("/",status_code=status.HTTP_200_OK)
async def registrar_cliente(cliente:ClienteUsuario):
    if type(buscar_cliente("email",cliente.email))==ClienteUsuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="El cliente se encuentra registrado")
    else:
        regisrar_cliente_service(cliente=cliente)        
        return {"message":"Se registro correctamente el usuario"}

@router_cliente.put("/",status_code=status.HTTP_200_OK)
async def actualizar_cliente(cliente:ClienteBase):
    try:
        actualizar_cliente_service(cliente)
        return {"message":"Se actualizó el cliente."}
    except:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="El cliente no existe.")

@router_cliente.delete("/{id}",status_code=status.HTTP_200_OK)
async def eliminar_cliente(id: str):
        found = eliminar_cliente_service(id=id)
        if found:
            return {"message":"Se eliminó el cliente."}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="El cliente no existe.")