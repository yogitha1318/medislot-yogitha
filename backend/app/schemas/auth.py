from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Literal

# Registration request
class RegisterRequest(BaseModel):
    name : str
    email : EmailStr
    password : str
    role : Literal["patient", "doctor", "admin"]

# Login request
class LoginRequest(BaseModel):
    email : EmailStr
    password : str

#Token Response
class TokenResponse(BaseModel):
    access_token :str
    token_type : str = "bearer"

# User Response
class UserResponse(BaseModel):
    id :int 
    name : str
    email : EmailStr
    role : Literal["patient","doctor","admin"]

    model_config = ConfigDict(from_attributes=True)

