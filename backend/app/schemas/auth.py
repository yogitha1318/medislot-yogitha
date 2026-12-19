from pydantic import BaseModel, EmailStr, ConfigDict, field_validator
from typing import Literal

# Registration request
class RegisterRequest(BaseModel):
    name : str
    email : EmailStr
    password : str
    role : Literal["patient", "doctor", "admin"]

    @field_validator("password")
    @classmethod
    def validate_password(cls, password :str):

        if len(password) < 8 :
            raise ValueError("Password must contain atleast 8 characters")

        if not any(char.isupper() for char in password):
            raise ValueError("password must contain atleast one uppercase letter")

        if not any(char.islower() for char in password):
            raise ValueError("password must contain atleast one lowercase letter")

        if not any(char.isdigit() for char in password):
            raise ValueError("password must contain atleast one digit ")

        if not any(char.isalnum() for char in password):
            raise ValueError("password must contain atleast one special character")

        if len(password.encode("utf-8")) > 72 :
            raise ValueError("Password cannot exceed 72 bytes")

        return password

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

