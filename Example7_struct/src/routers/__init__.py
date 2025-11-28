from fastapi import APIRouter

from src.routers.auth import router as auth_router
from src.routers.users import router as user_router

main_router = APIRouter()

main_router.include_router(auth_router, tags=["Аутентификация"])
main_router.include_router(user_router, tags=["Пользователи"])