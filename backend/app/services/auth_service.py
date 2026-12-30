from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

import math

from app.models.user import User
from app.schemas.auth import RegisterRequest
from app.core.security import hash_password, verify_password
from datetime import datetime, timedelta, timezone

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

    # Get current UTC time
    current_time = datetime.now(timezone.utc)

    # Check whether account is locked
    if user.locked_until is not None:
        # Make database datetime timezone-aware if necessary
        locked_until = user.locked_until

        if locked_until.tzinfo is None:
            locked_until = locked_until.replace(tzinfo=timezone.utc)

        if current_time < locked_until:
            remaining_seconds= math.ceil(
                (locked_until - current_time).total_seconds()
            )

            return {
                "status":"locked",
                "remaining_seconds" : remaining_seconds
            }
            

        # Lockout expired: reset old attempts
        user.failed_attempts = 0
        user.locked_until = None

    #verify the password
    if not verify_password(password, user.password_hash):

        # Increase failed login attempts
        user.failed_attempts += 1

        # Lock account after 5 incorrect attempts
        if user.failed_attempts >= 5:
            user.locked_until = current_time + timedelta(minutes=15)

        db.commit()

        if user.locked_until is not None:
            remaining_seconds= math.ceil(
                (user.locked_until - current_time).total_seconds()
            )
            return {
                "status":"locked",
                "remaining_seconds": remaining_seconds
            }
            # return "locked"
        
        return None

    # Successful login: reset failed attempts
    user.failed_attempts = 0
    user.locked_until = None

    db.commit()


    return user