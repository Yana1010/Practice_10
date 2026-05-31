from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from functools import reduce
import threading
import time

# =====================================================================
# РЕАЛІЗАЦІЯ ФУНКЦІЙ ТА ЛОГІКИ ЗАВДАНЬ
# =====================================================================

counter = 0
lock = threading.Lock()

# До завдання 1
def increment_unsafe():
    global counter
    for _ in range(100000):
        counter += 1

# До завдання 2
def increment_safe():
    global counter
    for _ in range(100000):
        with lock:
            counter += 1

# До завдання 3
def increment_pure(x):
    return x + 1

# До завдання 4
def square(x):
    return x * x

# До завдання 5
def parallel_map(func, data):
    with ThreadPoolExecutor() as executor:
        return list(executor.map(func, data))

# До завдання 7
def heavy_task(x):
    total = 0
    for i in range(5_000_000):  # Оптимізовано для швидкого тестування
        total += i * x
    return total

# До завдання 9
def pipeline(data, steps):
    current_data = data
    for step in steps:
        current_data = step(current_data)
    return current_data

# До завдання 10
def risky(x):
    if x == 0:
        raise ValueError("Division by zero")
    return 10 / x

def safe_wrapper(func, x):
    try:
        return ("ok", func(x))
    except Exception as e:
        return ("error", str(e))

def safe_parallel_map(func, data):
    with ThreadPoolExecutor() as executor:
        return list(executor.map(lambda item: safe_wrapper(func, item), data))

# До завдання 12
def fetch_data(x):
    time.sleep(0.1)  # Зменшено затримку для демонстрації
    return x


# =====================================================================
# ЗАПУСК ТА ПЕРЕВІРКА РЕЗУЛЬТАТІВ
# =====================================================================
if __name__ == "__main__":

    # --- Завдання 1. Race condition ---
    print("--- Завдання 1 ---")
    for i in range(3):
        counter = 0
        t1 = threading.Thread(target=increment_unsafe)
        t2 = threading.Thread(target=increment_unsafe)
        t1.start()
        t2.start()
        t1.join()
        t2.join()
        print(f"Спроба {i+1}: counter = {counter} (Очікувалось: 200000)")

    # --- Завдання 2. Lock ---
    print("\n--- Завдання 2 ---")
    counter = 0
    t1 = threading.Thread(target=increment_safe)
    t2 = threading.Thread(target=increment_safe)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print(f"З використанням Lock: counter = {counter}")

    # --- Завдання 3. Без mutable state ---
    print("\n--- Завдання 3 ---")
    initial_list = [1, 2, 3, 4, 5]
    pure_result = [increment_pure(x) for x in initial_list]
    print(f"Початковий список: {initial_list}")
    print(f"Результат (чисті функції): {pure_result}")

    # --- Завдання 4. ThreadPoolExecutor ---
    print("\n--- Завдання 4 ---")
    data_4 = [1, 2, 3, 4, 5]
    with ThreadPoolExecutor() as executor:
        res_4 = list(executor.map(square, data_4))
    print(f"Квадрати паралельно: {res_4}")

    # --- Завдання 5. Паралельний map ---
    print("\n--- Завдання 5 ---")
    print(f"parallel_map: {parallel_map(square, [10, 20, 30])}")

    # --- Завдання 6. Порівняння часу ---
    print("\n--- Завдання 6 ---")
    data_6 = range(100_000)
    
    start = time.time()
    list(map(square, data_6))
    time_normal = time.time() - start
    
    start = time.time()
    parallel_map(square, data_6)
    time_parallel = time.time() - start
    
    print(f"Звичайний map: {time_normal:.4f} сек")
    print(f"Parallel map: {time_parallel:.4f} Evaluation")

    # --- Завдання 7. CPU-bound задача ---
    print("\n--- Завдання 7 ---")
    data_7 = [1, 2, 3, 4]
    
    start = time.time()
    list(map(heavy_task, data_7))
    print(f"Послідовно: {time.time() - start:.4f} сек")
    
    start = time.time()
    with ThreadPoolExecutor() as executor:
        list(executor.map(heavy_task, data_7))
    print(f"ThreadPool: {time.time() - start:.4f} сек")
    
    start = time.time()
    with ProcessPoolExecutor() as executor:
        list(executor.map(heavy_task, data_7))
    print(f"ProcessPool: {time.time() - start:.4f} сек")

    # --- Завдання 8 & 9. Паралельний pipeline ---
    print("\n--- Завдання 8 & 9 ---")
    data_8 = range(100)
    steps = [
        lambda data: parallel_map(lambda x: x * x, data),
        lambda data: list(filter(lambda x: x > 100, data)),
        lambda data: reduce(lambda acc, x: acc + x, data, 0)
    ]
    print(f"Результат pipeline: {pipeline(data_8, steps)}")

    # --- Завдання 10. Safe execution ---
    print("\n--- Завдання 10 ---")
    print(f"Safe parallel map: {safe_parallel_map(risky, [2, 0, 5])}")

    # --- Завдання 11. Обробка транзакцій ---
    print("\n--- Завдання 11 ---")
    transactions = range(10_000)
    tx_steps = [
        lambda data: list(filter(lambda x: x % 2 == 0, data)),
        lambda data: parallel_map(lambda x: x * 10, data),
        lambda data: sum(data)
    ]
    print(f"Сума транзакцій: {pipeline(transactions, tx_steps)}")

    # --- Завдання 12. API simulation ---
    print("\n--- Завдання 12 ---")
    api_items = list(range(5))
    
    start = time.time()
    list(map(fetch_data, api_items))
    time_seq = time.time() - start
    
    start = time.time()
    parallel_map(fetch_data, api_items)
    time_para = time.time() - start
    
    print(f"Послідовний fetch: {time_seq:.4f} сек")
    print(f"Паралельний fetch: {time_para:.4f} сек")