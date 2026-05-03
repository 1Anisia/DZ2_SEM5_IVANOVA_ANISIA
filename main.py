from fastapi import FastAPI
import time

app = FastAPI()

@app.get("/") # тест
def hello():
    return {"message": "Hello, world!"}

@app.post("/process")
def process():
    print("Начал обработку")
    time.sleep(2)
    print("Закончил обработку")
    return {"status": "done"}