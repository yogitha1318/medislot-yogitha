import bcrypt

import jwt

from datetime import datetime, timedelta, timezone

from app.core.config import settings

def hash_password(password :str) -> str:
    password_bytes = password.encode("utf-8")

    if len(password_bytes) > 72:
        raise ValueError("Password cannot exceed 72 bytes")

    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password_bytes, salt)

    return hashed_password.decode("utf-8")


def verify_password(plain_password : str , hashed_password : str) -> bool:

    password_bytes = plain_password.encode("utf-8")
    hashed_bytes = hashed_password.encode("utf-8")

    if len(password_bytes) > 72 :
        return False

    try :
        return bcrypt.checkpw(password_bytes, hashed_bytes)

    except (ValueError, TypeError) :
        return False


#JWT token generation
def create_access_token(data : dict) -> str :
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes = settings.access_token_expire_minutes)

    to_encode.update({"exp":expire})

    encoded_jwt = jwt.encode(
        to_encode,
        settings.jwt_secret_key,
        algorithm= settings.jwt_algorithm
    )

    return encoded_jwt

# JWT token decoding and validation
def decode_access_token(token : str) -> dict | None :
    try :
        payload = jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms=[settings.jwt_algorithm]
        )

        return payload
    
    except jwt.ExpiredSignatureError:
        return None 
    
    except jwt.InvalidTokenError :
        return None

