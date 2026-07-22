def greet(name, suffix="同学"):
    return f"你好，{name}{suffix}"

square = lambda x: x * x
print(greet("星星"), square(5))