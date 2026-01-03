# 1. Декоратор для логирования (запись действий)
def log_decorator(func):
    def wrapper(x):
        print(f"[LOG] Вызываем {func.__name__}({x})")
        result = func(x)
        print(f"[LOG] Результат: {result}")
        return result
    return wrapper
# 2. Декоратор для проверки типа аргумента
def check_type_decorator(func):
    def wrapper(x):
        if not isinstance(x, (int, float)):
            print(f"[ERROR] {x} должен быть числом")
            return None
        return func(x)
    return wrapper
# 3. Декоратор для измерения времени
def time_decorator(func):
    import time
    def wrapper(x):
        start = time.time()
        result = func(x)
        end = time.time()
        print(f"[TIME] {func.__name__}: {end-start:.6f} сек")
        return result
    return wrapper