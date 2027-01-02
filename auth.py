import jwt
from config import settings
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
from datetime import UTC , timedelta , datetime


pass_hash= PasswordHash.recommended()

oauth2_schema= OAuth2PasswordBearer(tokenUrl='api/user/token')


def hash_passwords(password:str) -> str:
    return pass_hash.hash(password)

def verify_password(plain_password:str , hash_password:str)->bool:
    return  verify_password(plain_password , hash_password)

def create_token(data:dict , expire_time:timedelta | None = None)->str:
    to_encode=data.copy
    if expire_time:
        expire = datetime.now(UTC) + expire_time
    else:
        expire = datetime.now(UTC) + expire_time(settings.default_expire_minutes)
    to_encode.update({'exp':expire})
    encoding= jwt.encode(
        to_encode,
        settings.secret_key.get_secret_value(),
        algorithm=settings.algorithm
    )

    return encoding

def verify_access_token(token:str) ->str | None:
    try:
        decoding=jwt.decode(
            token,
            settings.secret_key.get_secret_value(),
            algorithm=settings.algorithm,
            options={'require':['exp','sub']}
    )
    except jwt.InvalidTokenError:
        return None
    
    else:
        return decoding.get('sub')