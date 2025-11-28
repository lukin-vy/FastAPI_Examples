import re
from pydantic import BaseModel, Field, field_validator, EmailStr, ConfigDict

user = {
    'user_name': 'BSPANKOV',
    'user_age': 30,
    'user_full_name': 'Панков Богдан Савельевич',
    'phone_number': '+80000000000',
    'email': 'Pankov@mail.ru'
}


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

new_user = UserSchema(**user)
print(repr(new_user))

""""
employee = {
    'user_name': 'BSPANKOV',
    'user_age': 30,
    'user_full_name': 'Панков Богдан Савельевич',
    'phone_number': '+80000000000',
    'email': 'Pankov@mail.ru',
    'position': 'Главный эксперт',
    'department': 'Отдел разработки',
    'team_lead_id': 32,
    'salary': 9999999999,
    'phone_model': 'iPhone 25 pro max plus super edition super hyper luxury'
}

class EmployeeSchema(UserSchema):
    position:str = Field(description='Должность')
    department:str = Field(description='Отдел')
    team_lead_id:int

    #model_config = ConfigDict(extra='forbid')

new_employee = EmployeeSchema(**employee)
print(repr(new_employee))
"""