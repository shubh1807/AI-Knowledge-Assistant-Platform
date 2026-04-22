import bcrypt
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_admin
from app.core.security import create_access_token
from app.models.user import User
from app.schemas.user import (
    LoginRequest,
    LoginResponse,
    RegisterRequest,
    RegisterResponse,
    RoleUpdateRequest,
    RoleUpdateResponse,
    TokenResponse,
)

router = APIRouter(prefix="/auth", tags=["auth"])


def _hash_password(plain: str) -> str:
    return bcrypt.hashpw(plain.encode(), bcrypt.gensalt()).decode()


def _verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode(), hashed.encode())


@router.post("/register", response_model=RegisterResponse, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    if db.query(User).filter(User.user_id == payload.user_id).first():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="user_id already registered")

    user = User(user_id=payload.user_id, hashed_password=_hash_password(payload.password))
    db.add(user)
    db.commit()

    return RegisterResponse(user_id=user.user_id, message="User registered successfully")


@router.post("/login", response_model=LoginResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.user_id == payload.user_id).first()
    if not user or not _verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    token = create_access_token(subject=user.user_id)
    return LoginResponse(message="Login successful", access_token=token)


@router.patch("/users/{user_id}/role", response_model=RoleUpdateResponse)
def assign_role(
    user_id: str,
    payload: RoleUpdateRequest,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    """Assign a role to a user. Admin only."""
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    user.role = payload.role
    db.commit()

    return RoleUpdateResponse(user_id=user.user_id, role=user.role, message="Role updated successfully")
