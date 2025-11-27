from fastapi import FastAPI
from fastapi import status
from app.routers.clientes_router import router_cliente
from app.routers.auth_router import router_auth
app = FastAPI()

app.include_router(router=router_cliente)
app.include_router(router=router_auth)


@app.get("/",status_code=status.HTTP_200_OK)
async def main():
    return [
        {"message":"Bienvenido a la API de clientes"},
        {"Author":"Brayan Neciosup Bolaños."}
    ]

"""
    ✅ Levantaremos la api desde este archivo: uvicorn main:app --reload
    💡 (Tener en cuenta la ubicación donde nos encontremos)
"""


"""
💡 ESTE ENDPOINT PERMITIRÁ REGISTRAR UN DATO DE EJEMPLO A LA BD
   PARA VERIFICAR QUE LA ARQUITECTURA DE LA API ESTE EN COMPLETO FUNCIONAMIENTO.
   USARLO EN PRUEBAS DE DOCKER (DESCOMENTARLO)
"""
from app.db.models.cliente_model import ClienteUsuario
from app.services.clientes_service import regisrar_cliente_service
@app.post("/dato-example",status_code=status.HTTP_201_CREATED)
async def registrar_dato_ejemplo(cliente:ClienteUsuario):
    """
    
    Datos del cliente para el body:
    
    {
        "nombre": "Brayan",
        "apellido": "Neciosup",
        "edad": 30,
        "email": "brayan@gmail.com",
        "enabled": true,
        "usuario": {
        "username": "admin",
        "password": "admin12345"
        }
    }
    
    """
    regisrar_cliente_service(cliente=cliente)
    return {"message":"Dato de ejemplo registrado correctamente"}