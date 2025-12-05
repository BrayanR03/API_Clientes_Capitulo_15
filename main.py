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