import time
import asyncio
import uvicorn
import threading
from fastapi import FastAPI

app = FastAPI()

@app.get('/sync/{id}')
def sync_func(id: int):
    print(f'sync, Потоков: {threading.active_count()}')
    print(f'sync {id}. Начало {time.time():.2f}')
    time.sleep(3)
    print(f'sync {id}. Конец {time.time():.2f}')

@app.get('/async/{id}')
async def async_func(id: int):
    print(f'async, Потоков: {threading.active_count()}')
    print(f'async {id}. Начало {time.time():.2f}')
    await asyncio.sleep(3)
    print(f'async {id}. Конец {time.time():.2f}')

if __name__ == '__main__':
    uvicorn.run('main:app', workers=1)