

def clientes_schema_bd(cliente):
    return {
     "id": str(cliente["_id"]),
     "nombre": cliente["nombre"],
     "apellido": cliente["apellido"],
     "edad": cliente["edad"],
     "email": cliente["email"],
     "enabled":cliente["enabled"],
     "usuario":cliente["usuario"]   
    }

def clientes_schema(cliente):
    return {
     "id": str(cliente["_id"]),
     "nombre": cliente["nombre"],
     "apellido": cliente["apellido"],
     "edad": cliente["edad"],
     "email":cliente["email"],
     "enabled":cliente["enabled"]
    }
    
def clientes_schema_listado(clientes)->list:
    
    return [clientes_schema(i) for i in clientes]
