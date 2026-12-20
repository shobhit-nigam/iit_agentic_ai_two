
def add(a, b):
    return a + b


def add(a: int, b: int) -> int:
    return a + b

print(add(10, 20))
print(add("Hello", "World"))