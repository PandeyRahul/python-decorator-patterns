import functools

class CountCalls:
    """A decorator written as a class, so it can keep state."""
    def __init__(self, func):
        functools.update_wrapper(self, func)   # same job as @functools.wraps
        self.func = func
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        return self.func(*args, **kwargs)

@CountCalls
def ping(host):
    return f"pong from {host}"

for host in ("a", "b", "c"):
    ping(host)
print(ping.__name__, "was called", ping.calls, "times")
