from fastapi import APIRouter, HTTPException, Response
from src.schemas.users import UserLoginSchema
from src.auth import security, config

router = APIRouter(prefix="", tags=["Аутентификация"])

@router.post('/login', summary='Аутентификация пользователя')
def login(credentials: UserLoginSchema, response: Response):
    if credentials.user_name == 'admin' and credentials.password == '123':
        token = security.create_access_token(uid='123456')
        response.set_cookie(config.JWT_ACCESS_COOKIE_NAME, token)
        return {'access_token': token}
    
    raise HTTPException(status_code=401, detail='Incorrect username or password')