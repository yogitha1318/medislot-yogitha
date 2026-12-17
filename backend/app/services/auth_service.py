from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.models.user import User
from app.schemas.auth import RegisterRequest
from app.core.security import hash_password, verify_password

# Register a new user
def register_user(db: Session, user_data :RegisterRequest):
    #check whether email already exists
    existing_user = db.scalar(
        select(User).where(User.email == user_data.email)
    )

    if existing_user:
        raise ValueError("Email already registered")

    #Hash the password
    hashed_password = hash_password(user_data.password)

    #Create new user
    new_user = User(
        name= user_data.name,
        email = user_data.email,
        password_hash= hashed_password,
        role= user_data.role
    )

    # Save user in DB
    try : 
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    except IntegrityError :
        db.rollback()
        raise ValueError("Email already Registered")

    return new_user

# Authenticate an existing user
def authenticate_user(db : Session , email: str, password :str):
    # Find user by email
    user = db.scalar(
        select(User).where(User.email ==email)

    )

    #check whether user exists
    if user is None:
        return None

    #verify the password
    if not verify_password(password, user.password_hash):
        return None

    return user