import asyncio, functools, inspect, time

def timed(func):
    if inspect.iscoroutinefunction(func):
        @functools.wraps(func)
        async def async_wrapper(*args, **kwargs):
            start = time.perf_counter()
            try:
                return await func(*args, **kwargs)
            finally:
                print(f"{func.__name__} (async) took {(time.perf_counter() - start) * 1000:.0f} ms")
        return async_wrapper

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"{func.__name__} took {(time.perf_counter() - start) * 1000:.0f} ms")
    return wrapper

@timed
async def fetch_user(uid):
    await asyncio.sleep(0.15)
    return {"id": uid}

@timed
def parse(data):
    return data["id"]

user = asyncio.run(fetch_user(42))
print(parse(user))
