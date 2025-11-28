import uvicorn
import re
from fastapi import FastAPI, HTTPException, Response, Depends, Cookie
from authx import AuthX, AuthXConfig
from pydantic import BaseModel, Field, field_validator, EmailStr
from typing import Optional

app = FastAPI()

users = [
    {
        'id': 1,
        'user_name': 'VSKOLOSOVA',
        'user_age': 25,
        'user_full_name': 'Колосова Вероника Семёновна',
        'phone_number': '+81607104697',
        'email': 'kolosova@mail.ru'
    },
    {
        'id': 2,
        'user_name': 'PNBELOV',
        'user_age': 27,
        'user_full_name': 'Белов Пётр Николаевич',
        'phone_number': '+85164794322',
        'email': 'Belov@mail.ru'
    }
]

# Для работы JWT токена
config = AuthXConfig(
    JWT_SECRET_KEY = 'MY_SECRET_KEY',
    JWT_ACCESS_COOKIE_NAME = 'access_token',
    JWT_TOKEN_LOCATION = ['cookies']
)

security = AuthX(config=config)





class UserLoginSchema(BaseModel):
    user_name:str
    password:str

@app.post('/login', summary='Аутентификация пользователя', tags=['Аутентификация'])
def login(credentials:UserLoginSchema, response: Response):

    if credentials.user_name == 'admin' and credentials.password == '123':
        token = security.create_access_token(uid='123456')
        response.set_cookie(config.JWT_ACCESS_COOKIE_NAME, token)

        return {'access_token': token}
    
    raise HTTPException(status_code=401, detail='Incorrect username or password')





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
    
@app.get('/users', 
    summary='Получить список пользователей',
    tags=['Пользователи'],
    dependencies=[Depends(security.access_token_required)]
)
def get_users() -> list[UserSchema]:
    return users



@app.get('/user/{user_id}',
    summary='Получить пользователя',
    tags=['Пользователи'],
    dependencies=[Depends(security.access_token_required)]
)
def get_user(user_id: int) -> UserSchema:
    for user in users:
        if user['id'] == user_id:
            return user
    raise HTTPException(status_code=404, detail=f'Пользователь с id = {user_id}, не найден!')



# Зависимость для получения токена из кук
async def get_token_from_cookies(access_token: Optional[str] = Cookie(None, alias="access_token")) -> str:
    if not access_token:
        raise HTTPException(status_code=401, detail="Token missing")
    return access_token



@app.post('/users', 
    summary='Добавить пользователя',
    tags=['Пользователи'],
    dependencies=[Depends(get_token_from_cookies)]
)
def create_user(user:UserSchema):
    user_id = len(users) + 1
    users.append({
        'id': user_id,
        'user_name': user.user_name,
        'user_age': user.user_age,
        'user_full_name': user.user_full_name,
        'phone_number': user.phone_number,
        'email': user.email
    })
    return {
        'success': True,
        'message': f'Пользователь добавлен с id ={user_id}'
    }



if __name__ == '__main__':
    uvicorn.run('main:app', reload=True)