import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/', summary='Главный EndPoint', tags=['Группа основных запросов'])
def root():
    return 'Hello from fastapi '

if __name__ == '__main__':
    uvicorn.run('main:app1', reload=True)