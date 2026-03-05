from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext

# Configuración secreta (En producción, usa variables de entorno)
SECRET_KEY = "MI_LLAVE_SUPER_SECRETA_123"
ALGORITHM = "HS256"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def encriptar_password(password):
    return pwd_context.hash(password)

def verificar_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def crear_token_acceso(data: dict):
    to_encode = data.copy()
    expira = datetime.utcnow() + timedelta(minutes=30)
    to_encode.update({"exp": expira})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)