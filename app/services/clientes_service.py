from app.repositories.clientes_repository import ClienteRepository
from app.db.schemas.cliente_schema import clientes_schema_listado,clientes_schema_bd
from app.core.security import hash_password,verify_password
from bson import ObjectId


repository_cliente = ClienteRepository()

def listar_clientes_service():
    clientes = repository_cliente.listar_clientes_repository()
    return clientes_schema_listado(clientes=clientes)

def buscar_cliente_bd_service(campo_bd:str,valor_bd):
    cliente = repository_cliente.buscar_cliente_bd_repository(campo_bd=campo_bd,valor_bd=valor_bd)
    return clientes_schema_bd(cliente=cliente)

def regisrar_cliente_service(cliente):
    dict_cliente = dict(cliente)
    del dict_cliente["id"]
    dict_cliente["usuario"]["password"] = hash_password(dict_cliente["usuario"]["password"])
    return repository_cliente.registrar_cliente_repository(cliente=dict_cliente)

def actualizar_cliente_service(cliente):
    dict_cliente = dict(cliente)
    del dict_cliente["id"]
    return repository_cliente.actualizar_cliente_repository(id=ObjectId(cliente.id),dict_cliente=dict_cliente)

def eliminar_cliente_service(id:str):
    return repository_cliente.eliminar_cliente_repository(id=ObjectId(id))

def buscar_usuario_cliente_service(username):
    return repository_cliente.buscar_usuario_cliente_repository(username=username)