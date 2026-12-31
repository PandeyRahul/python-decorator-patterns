import functools, inspect

def validate(**checks):
    def decorator(func):
        sig = inspect.signature(func)
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            bound = sig.bind(*args, **kwargs)
            bound.apply_defaults()               # check default values too
            for name, (check, message) in checks.items():
                value = bound.arguments[name]
                if not check(value):
                    raise ValueError(f"{name}={value!r}: {message}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@validate(amount=(lambda x: x > 0, "must be positive"),
          currency=(lambda c: c in {"INR", "USD", "EUR"}, "unsupported currency"))
def pay(amount, currency="INR"):
    return f"paid {amount} {currency}"

print(pay(500))
for bad in [(-20, "USD"), (100, "JPY")]:
    try:
        pay(*bad)
    except ValueError as e:
        print("ValueError:", e)
