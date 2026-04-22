from pydantic import BaseModel


class RegisterRequest(BaseModel):
    user_id: str
    password: str


class RegisterResponse(BaseModel):
    user_id: str
    message: str
