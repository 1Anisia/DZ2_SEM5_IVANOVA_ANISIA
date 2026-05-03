import redis
import time

r = redis.Redis(host='localhost', port=6379, decode_responses=True)
print("Worker started. Waiting for tasks...")

completed = 0

while True:
    task = r.brpop("tasks", timeout=0)
    if task is None:
        continue

    task_name = task[1]
    received_at = time.time()
    print(f"Взял задачу: {task_name}")

    time.sleep(2)

    completed += 1
    elapsed = time.time() - received_at
    print(f"Выполнена: {task_name} | время: {elapsed:.2f}с | всего выполнено: {completed}")