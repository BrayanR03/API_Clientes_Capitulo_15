from pydantic import BaseModel
from datetime import date

class ClienteBase(BaseModel):
    id: str | None = None
    nombre: str | None = None
    apellido: str | None = None
    edad: int | None = None
    email: str | None = None
    enabled: bool | None = None

class ClienteUsuario(ClienteBase):
    usuario: dict


