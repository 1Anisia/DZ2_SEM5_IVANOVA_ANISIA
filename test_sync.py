import requests
import time

LOG_FILE = "results_sync_sequential.txt"

def log(text, file):
    print(text)
    file.write(text + "\n")

def test_sequential(count, file):
    log(f"\n--- {count} запросов подряд ---", file)
    start_time = time.time()
    response_times = []

    for i in range(count):
        req_start = time.time()
        response = requests.post("http://127.0.0.1:8000/process")
        req_time = time.time() - req_start
        response_times.append(req_time)
        if count <= 10:
            log(f"  Запрос {i+1}: {req_time:.2f}с, ответ {response.json()}", file)

    total_time = time.time() - start_time
    avg_time = sum(response_times) / len(response_times)

    log(f"Общее время: {total_time:.2f} секунд", file)
    log(f"Среднее время на запрос: {avg_time:.2f} секунд", file)
    return total_time, avg_time


with open(LOG_FILE, "w", encoding="utf-8") as f:
    log("=" * 50, f)
    log("СИНХРОННЫЙ СЕРВЕР — ПОСЛЕДОВАТЕЛЬНЫЕ ЗАПРОСЫ", f)
    log("=" * 50, f)
    test_sequential(10, f)
    test_sequential(50, f)
    test_sequential(100, f)

print(f"\nРезультаты сохранены в {LOG_FILE}")