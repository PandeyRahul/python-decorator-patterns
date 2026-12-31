import functools, random, time

def retry(times=3, delay=0.1, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    if attempt == times:
                        raise
                    wait = delay * 2 ** (attempt - 1)      # 0.1, 0.2, 0.4 ...
                    print(f"attempt {attempt} failed ({e}), retrying in {wait:.1f}s")
                    time.sleep(wait)
        return wrapper
    return decorator

calls = {"n": 0}

@retry(times=4, delay=0.1, exceptions=(ConnectionError,))
def flaky_api():
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError("timeout")
    return "ok"

print(flaky_api())
