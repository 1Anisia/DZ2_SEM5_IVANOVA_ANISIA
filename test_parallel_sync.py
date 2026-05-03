import requests
import time
import threading

LOG_FILE = "results_sync_parallel.txt"

def log(text, file):
    print(text)
    file.write(text + "\n")

def test_parallel(count, file):
    log(f"\n--- {count} параллельных запросов ---", file)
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
    log(f"Общее время (все завершились): {total_time:.2f} секунд", file)
    log(f"Среднее время ответа: {sum(times)/len(times):.2f} секунд", file)
    log(f"Макс: {max(times):.2f}с  Мин: {min(times):.2f}с", file)
    return total_time


with open(LOG_FILE, "w", encoding="utf-8") as f:
    log("=" * 50, f)
    log("СИНХРОННЫЙ СЕРВЕР — ПАРАЛЛЕЛЬНЫЕ ЗАПРОСЫ", f)
    log("=" * 50, f)
    test_parallel(10, f)
    test_parallel(20, f)

print(f"\nРезультаты сохранены в {LOG_FILE}")