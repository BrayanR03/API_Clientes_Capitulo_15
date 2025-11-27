from fastapi import APIRouter
from fastapi import HTTPException
from fastapi import status
from fastapi import Depends
from app.services.clientes_service import buscar_usuario_cliente_service

import jwt
from jwt.exceptions import InvalidTokenError
from jwt.exceptions import ExpiredSignatureError
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer
from fastapi.security import OAuth2PasswordRequestForm

from app.db.models.cliente_model import ClienteBase
from app.core.security import verify_password
from datetime import datetime,timedelta,timezone

from app.utils.helpers import cliente_usuario_bd,cliente_bd

from app.core.config import settings

router_auth = APIRouter(
    prefix="/auth",
    responses={404:{"message":"Ruta no encontrada"}},
    tags={"authentication"}
)

oauth2 = OAuth2PasswordBearer(tokenUrl="login")

ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_DURATION = settings.ACCESS_TOKEN_DURATION
SECRET = settings.SECRET

crypt = CryptContext(schemes=["bcrypt"])


async def auth_cliente_jwt(token: str = Depends(oauth2)):
    exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Creadenciales de autenticación inválidas",
        headers={"WWW-Authenticate":"Bearer"}
    )
    
    try:
        username = jwt.decode(token,key=SECRET,algorithms=[ALGORITHM]).get("sub")
        
        if username is None:
            raise exception
        
    except ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_408_REQUEST_TIMEOUT,
            detail="El token ha expirado",
            headers={"WWW-Authenticate":"Bearer"}
        )
        
    except InvalidTokenError:
        raise exception
    
    return cliente_bd(username)
    
async def current_cliente(cliente:ClienteBase = Depends(auth_cliente_jwt)):
    
    """💡 Lógica de negocio del usuario, en este caso, validar si 
          el usuario del cliente está habilitado o no.
    """
    
    if not cliente.enabled:
        raise HTTPException(status_code=status.HTTP_406_NOT_ACCEPTABLE,detail="Usuario del cliente inactivo")
    return cliente

@router_auth.post("/login",status_code=status.HTTP_200_OK)
async def login(form:OAuth2PasswordRequestForm = Depends()):
    username_bd = buscar_usuario_cliente_service(form.username)
    
    if not username_bd:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="El usuario es incorrecto")
    
    username = cliente_usuario_bd(username_bd)
    if not verify_password(password_text_plain=form.password,password_hash=username["password"]):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="La contraseña es incorrecta")
    
    tiempo_expiracion_access_token = datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_DURATION)
    
    access_token = {
        "sub":username["username"],
        "exp":tiempo_expiracion_access_token
    }
    
    return {
        "access_token":jwt.encode(access_token,key=SECRET,algorithm=ALGORITHM),
        "token_type":"bearer"
    }
    