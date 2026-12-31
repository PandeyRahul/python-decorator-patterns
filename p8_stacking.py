import functools

def tag(label):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            print(f"enter {label}")
            result = func(*args, **kwargs)
            print(f"exit  {label}")
            return result
        return wrapper
    return decorator

@tag("A")      # outermost: runs first, finishes last
@tag("B")
@tag("C")      # closest to the function
def work():
    print("  work()")

work()
