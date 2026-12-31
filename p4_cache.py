import functools, time

@functools.lru_cache(maxsize=128)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

start = time.perf_counter()
print(fib(80))
print(f"{(time.perf_counter() - start) * 1000:.2f} ms")
print(fib.cache_info())
