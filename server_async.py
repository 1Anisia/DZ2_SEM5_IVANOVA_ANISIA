from fastapi import FastAPI
import redis
import time

app = FastAPI()

r = redis.Redis(host='localhost', port=6379, decode_responses=True)

@app.post("/process")
def process():
    r.lpush("tasks", f"task_{int(time.time() * 1000)}")
    return {"status": "accepted", "message": "Task added to queue"}

@app.get("/")
def hello():
    return {"message": "Async server is running"}