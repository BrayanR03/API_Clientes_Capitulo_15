
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"])

def hash_password(password: str)->str:
    return pwd_context.hash(password)

def verify_password(password_text_plain:str, password_hash:str )->bool:
    return pwd_context.verify(password_text_plain,password_hash) 