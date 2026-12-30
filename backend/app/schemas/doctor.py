
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

class DoctorCreate(BaseModel):
    name : str = Field(min_length= 2, max_length= 100)
    email : EmailStr
    password :str = Field(min_length=8)
    specialization : Literal [
        "General",
        "Dental",
        "ENT",
        "Skin",
        "Child"
    ] 
    consultation_fee : Decimal = Field (gt=0)


class DoctorUpdate(BaseModel):
    name: str | None = Field(
        # deafult = None means Optinal Field
        default=None,
        min_length=2,
        max_length=100
    )
    email: EmailStr | None = None
    specialization: Literal[
        "General",
        "Dental",
        "ENT",
        "Skin",
        "Child"
    ] | None = None
    consultation_fee: Decimal | None = Field(
        default=None,
        gt=0
    )


# We must never return password_hash to the client.
# First create a small schema for public user information

class UserSummary(BaseModel):
    id: int
    name: str
    email: EmailStr


class DoctorResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    specialization: str
    consultation_fee: Decimal
    user: UserSummary





