import functools
from typing import Callable, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

def log_calls(func: Callable[P, R]) -> Callable[P, R]:
    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@log_calls
def calculate_total(a: int, b: int) -> int:
    return a + b

print(calculate_total(2, 3))
# calculate_total("2", 3)   # mypy/pyright now flag this: "str" is not "int"
