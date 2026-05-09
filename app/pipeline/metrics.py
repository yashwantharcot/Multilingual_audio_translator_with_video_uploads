# metrics.py
import time
import psutil

def measure_latency(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        duration = time.time() - start
        print(f"[Latency] {func.__name__}: {duration:.2f} sec")
        return result
    return wrapper

def memory_usage():
    process = psutil.Process()
    mem = process.memory_info().rss / (1024 * 1024)
    print(f"[Memory] Used: {mem:.2f} MB")
