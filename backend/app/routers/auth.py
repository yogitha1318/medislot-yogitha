
from fastapi import APIRouter, Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordBearer
# from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
# from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.schemas.auth import (
    RegisterRequest,
    LoginRequest,
    TokenResponse,
    UserResponse
)
from app.services.auth_service import (
    register_user,
    authenticate_user
)
# from app.core.security import create_access_token, decode_access_token
from app.core.security import create_access_token
from app.core.dependencies import get_current_user, require_role

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")
# bearer_scheme = HTTPBearer()

# Register
@router.post(
    "/register",
    response_model= UserResponse,
    status_code= status.HTTP_201_CREATED
)
def register(
    user_data : RegisterRequest,
    db : Session = Depends(get_db)
):
    try : 
        new_user = register_user(db,user_data)
        return new_user
    
    except ValueError as error:
        raise HTTPException(
            status_code= status.HTTP_409_CONFLICT,
            detail= str(error)
        )

#login
@router.post("/login", response_model= TokenResponse)
def login(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):
    user= authenticate_user(
        db,
        login_data.email,
        login_data.password
    )

    # Check whether account is locked
    if isinstance(user,dict) and user.get("status")== "locked":
        raise HTTPException(
            status_code= status.HTTP_423_LOCKED,
            detail={
                "message":"Account is locked",
                "remaining_seconds": user["remaining_seconds"]
            }
        )
    # if user == "locked":
    #     raise HTTPException(
    #         status_code=status.HTTP_423_LOCKED,
    #         detail="Account is locked. Please try again after 15 minutes."
    #     )


    # Check invalid credentials
    if user is None:
        raise HTTPException(
            status_code= status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )
    # Generate access token
    access_token= create_access_token(
        {"sub":str(user.id)}
    )
    return{
        "access_token" : access_token,
        "token_type" : "bearer"
    }

# Get current logged-in user
# def get_current_user(
#     token: str = Depends(oauth2_scheme),
#     db: Session = Depends(get_db)
# ):


# def get_current_user(
#     credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
#     db: Session = Depends(get_db)
# ):

#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Invalid or expired token",
#         headers={"WWW-Authenticate": "Bearer"}
#     )

#     # payload = decode_access_token(token)
#     payload = decode_access_token(credentials.credentials)

#     if payload is None:
#         raise credentials_exception

#     user_id = payload.get("sub")

#     if user_id is None:
#         raise credentials_exception

#     try:
#         user_id = int(user_id)
#     except (ValueError, TypeError):
#         raise credentials_exception

#     user = db.scalar(
#         select(User).where(User.id == user_id)
#     )

#     if user is None:
#         raise credentials_exception

#     return user


# Get logged-in user's details
@router.get("/me", response_model=UserResponse)
def get_me(
    current_user: User = Depends(get_current_user)
):
    return current_user

# Temporary endpoint to test admin authorization
@router.get(
    "/admin-check",
    dependencies=[Depends(require_role("admin"))]
)
def admin_check():
    return {"message": "Admin access granted"}

