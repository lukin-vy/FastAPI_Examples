# Временная база данных (в реальном проекте заменить на настоящую БД)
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

def get_users():
    return users

def get_user_by_id(user_id: int):
    for user in users:
        if user['id'] == user_id:
            return user
    return None

def create_user(user_data: dict):
    user_id = len(users) + 1
    new_user = {
        'id': user_id,
        **user_data
    }
    users.append(new_user)
    return user_id