from typing import Literal

from pydantic import BaseModel, Field


class RegisterRequest(BaseModel):
    user_id: str
    password: str = Field(min_length=8, max_length=72)


class RegisterResponse(BaseModel):
    user_id: str
    message: str


class LoginRequest(BaseModel):
    user_id: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginResponse(BaseModel):
    message: str
    access_token: str
    token_type: str = "bearer"


class RoleUpdateRequest(BaseModel):
    role: Literal["admin", "user", "viewer"]


class RoleUpdateResponse(BaseModel):
    user_id: str
    role: str
    message: str
