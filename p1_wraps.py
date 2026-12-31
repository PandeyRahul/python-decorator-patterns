import functools

def log_calls_2023(func):            # the version from my 2023 post
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

def log_calls(func):                 # the fixed version
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@log_calls_2023
def calculate_sum(a, b):
    """Add two numbers."""
    return a + b

@log_calls
def calculate_total(a, b):
    """Add two numbers."""
    return a + b

print(calculate_sum.__name__, "|", calculate_sum.__doc__)
print(calculate_total.__name__, "|", calculate_total.__doc__)
