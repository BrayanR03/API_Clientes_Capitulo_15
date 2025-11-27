from app.db.cliente_mongodb import database


class ClienteRepository:
    
    def listar_clientes_repository(self):
        return database.clientes.find()
    
    def buscar_cliente_bd_repository(self,campo_bd:str,valor_bd):
        return database.clientes.find_one({campo_bd:valor_bd})
    
    def registrar_cliente_repository(self,cliente):
        return database.clientes.insert_one(cliente)
    
    def actualizar_cliente_repository(self,id,dict_cliente):
        return database.clientes.find_one_and_replace({"_id":id},dict_cliente)
    
    def eliminar_cliente_repository(self,id:str):
        return database.clientes.find_one_and_delete({"_id":id})
    
    def buscar_usuario_cliente_repository(self,username):
        return database.clientes.find_one({"usuario.username":username})
