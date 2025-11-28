import uvicorn
from fastapi import FastAPI, HTTPException, Body

app = FastAPI()

users = [
    {
        'id': 1,
        'user_name': 'VSKOLOSOVA',
        'user_age': 25,
        'user_full_name': 'Колосова Вероника Семёновна',
        'phone_number': '81607104697',
        'email': 'kolosova@mail.ru'
    },
    {
        'id': 2,
        'user_name': 'PNBELOV',
        'user_age': 27,
        'user_full_name': 'Белов Пётр Николаевич',
        'phone_number': '85164794322',
        'email': 'Belov@mail.ru'
    }
]

@app.get('/users', summary='Получить список пользователей', tags=['Пользователи'])
def get_users():
    return users

@app.get('/user/{user_id}', summary='Получить пользователя', tags=['Пользователи'])
def get_user(user_id: int):
    for user in users:
        if user['id'] == user_id:
            return user
    raise HTTPException(status_code=404, detail=f'Пользователь с id = {user_id}, не найден!')

@app.post('/users', summary='Добавить пользователя', tags=['Пользователи'])
def create_user(post_data=Body()):
    user_id = len(users) + 1
    users.append({
        'id': user_id,
        'user_name': post_data['user_name'],
        'user_age': post_data['user_age'],
        'user_full_name': post_data['user_full_name'],
        'phone_number': post_data['phone_number'],
        'email': post_data['email']
    })
    return {
        'success': True,
        'message': f'Пользователь добавлен с id ={user_id}'
    }

if __name__ == '__main__':
    uvicorn.run('main:app', reload=True)