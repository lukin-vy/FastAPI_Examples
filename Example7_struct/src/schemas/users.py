import re
from pydantic import BaseModel, Field, field_validator, EmailStr
from typing import Optional

class UserLoginSchema(BaseModel):
    user_name:str
    password:str

class UserSchema(BaseModel):
    user_name:str | None
    user_age:int = Field(ge=18, le=90)
    user_full_name:str = Field(max_length=80)
    phone_number:str
    email:EmailStr

    @field_validator("phone_number")
    @classmethod
    def validate_phone_number(cls, values: str) -> str:
        if not re.match(r'^\+\d{1,15}$', values):
            raise ValueError('Номер телефона должен начинаться с "+" и содержать от 1 до 15 цифр')
        return values
    
class UserResponseSchema(BaseModel):
    id: int
    user_name: Optional[str] = None
    user_age: int
    user_full_name: str
    phone_number: str
    email: str

class CreateUserResponse(BaseModel):
    success: bool
    message: str