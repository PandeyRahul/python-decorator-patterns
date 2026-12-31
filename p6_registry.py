COMMANDS = {}

def command(name):
    def decorator(func):
        COMMANDS[name] = func        # register, return the function unchanged
        return func
    return decorator

@command("greet")
def greet(who):
    return f"Hello, {who}!"

@command("shout")
def shout(who):
    return f"HEY {who.upper()}!"

print(sorted(COMMANDS))
for name in ("greet", "shout"):
    print(COMMANDS[name]("Rahul"))
