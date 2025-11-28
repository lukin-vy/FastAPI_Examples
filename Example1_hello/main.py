from fastapi import FastAPI

app = FastAPI()

@app.get('/', summary='Главный EndPoint', tags=['Группа основных запросов'])
def root():
    return 'Hello from fastapi'