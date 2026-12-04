import functools
import time
from typing import Any, Callable, Dict

class PerformanceOptimizer:
    _cache: Dict[tuple, Any] = {}

    @staticmethod
    def memoize(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            key = (func.__name__, args, frozenset(kwargs.items()))
            if key not in PerformanceOptimizer._cache:
                PerformanceOptimizer._cache[key] = func(*args, **kwargs)
            return PerformanceOptimizer._cache[key]
        return wrapper

def batch_process(data: list, chunk_size: int = 100) -> list:
    return [data[i:i + chunk_size] for i in range(0, len(data), chunk_size)]

@PerformanceOptimizer.memoize
def compute_heavy_task(n: int) -> int:
    time.sleep(1)
    return sum(i * i for i in range(n))

if __name__ == '__main__':
    data_chunks = batch_process(list(range(1000)))
    result = compute_heavy_task(100)
    print(f'Processed {len(data_chunks)} chunks, result: {result}')