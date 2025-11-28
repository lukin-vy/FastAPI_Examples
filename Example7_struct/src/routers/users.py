from fastapi import APIRouter, HTTPException, Depends
from src.schemas.users import UserSchema, UserResponseSchema, CreateUserResponse
from src.dependencies import auth_dependency, cookie_dependency
from src.database import get_users, get_user_by_id, create_user

router = APIRouter(prefix="", tags=["Пользователи"])

@router.get('/users', 
    summary='Получить список пользователей',
    response_model=list[UserResponseSchema]
)
def get_users_list(dependency = Depends(auth_dependency)):
    return get_users()

@router.get('/user/{user_id}',
    summary='Получить пользователя',
    response_model=UserResponseSchema
)
def get_user(user_id: int, dependency = Depends(auth_dependency)):
    user = get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail=f'Пользователь с id = {user_id}, не найден!')
    return user

@router.post('/users', 
    summary='Добавить пользователя',
    response_model=CreateUserResponse
)
def create_new_user(user: UserSchema, dependency = Depends(cookie_dependency)):
    user_data = {
        'user_name': user.user_name,
        'user_age': user.user_age,
        'user_full_name': user.user_full_name,
        'phone_number': user.phone_number,
        'email': user.email
    }
    
    user_id = create_user(user_data)
    return {
        'success': True,
        'message': f'Пользователь добавлен с id ={user_id}'
    }