import requests
import time
import threading
import redis

LOG_FILE = "results_async.txt"

r = redis.Redis(host='localhost', port=6379, decode_responses=True)

def log(text, file):
    print(text)
    file.write(text + "\n")

def test_async_sequential(count, file):
    log(f"\n--- {count} запросов подряд (асинхронный сервер) ---", file)
    r.delete("tasks")

    start_time = time.time()
    response_times = []

    for i in range(count):
        req_start = time.time()
        response = requests.post("http://127.0.0.1:8000/process")
        req_time = time.time() - req_start
        response_times.append(req_time)
        if count <= 10:
            log(f"  Запрос {i+1}: {req_time:.4f}с, ответ {response.json()}", file)

    api_total_time = time.time() - start_time
    queue_size = r.llen("tasks")

    log(f"Время получения всех ответов API: {api_total_time:.3f} секунд", file)
    log(f"Среднее время ответа API: {sum(response_times)/len(response_times):.4f} секунд", file)
    log(f"Задач ещё в очереди (не выполнено): {queue_size}", file)
    log(f"Воркеру ещё работать примерно: {queue_size * 2} секунд", file)
    log(f"(API уже свободен, задачи выполняются в фоне)", file)
    return api_total_time


def test_async_parallel(count, file):
    log(f"\n--- {count} параллельных запросов (асинхронный сервер) ---", file)
    r.delete("tasks")
    results = {}

    def send_request(i):
        start = time.time()
        response = requests.post("http://127.0.0.1:8000/process")
        results[i] = time.time() - start

    total_start = time.time()
    threads = [threading.Thread(target=send_request, args=(i,)) for i in range(count)]
    for t in threads: t.start()
    for t in threads: t.join()
    total_time = time.time() - total_start

    times = list(results.values())
    queue_size = r.llen("tasks")

    log(f"Время пока все клиенты получили ответ: {total_time:.3f} секунд", file)
    log(f"Среднее время ответа API: {sum(times)/len(times):.4f} секунд", file)
    log(f"Макс: {max(times):.4f}с  Мин: {min(times):.4f}с", file)
    log(f"Задач в очереди на выполнение: {queue_size}", file)
    log(f"Воркеру ещё работать примерно: {queue_size * 2} секунд", file)


with open(LOG_FILE, "w", encoding="utf-8") as f:
    log("=" * 50, f)
    log("АСИНХРОННЫЙ СЕРВЕР — ПОСЛЕДОВАТЕЛЬНЫЕ ЗАПРОСЫ", f)
    log("=" * 50, f)
    test_async_sequential(1, f)
    test_async_sequential(10, f)
    test_async_sequential(50, f)
    test_async_sequential(100, f)

    log("\n" + "=" * 50, f)
    log("АСИНХРОННЫЙ СЕРВЕР — ПАРАЛЛЕЛЬНЫЕ ЗАПРОСЫ", f)
    log("=" * 50, f)
    test_async_parallel(10, f)
    test_async_parallel(20, f)

print(f"\nРезультаты сохранены в {LOG_FILE}")