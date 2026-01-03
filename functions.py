from decorators import log_decorator, check_type_decorator, time_decorator
import math

# Функция 1: x²
@check_type_decorator
def square(x):
    return x ** 2

# Функция 2: x³
@check_type_decorator
@log_decorator
def cube(x):
    return x ** 3

# Функция 3: sin(x)
@check_type_decorator
def sinus(x):
    return math.sin(x)

# Функция 4: e^x
@check_type_decorator
@time_decorator
def exponential(x):
    return math.exp(x)

# Функция 5: log(|x|+1)
@check_type_decorator
def logarithm(x):
    return math.log(abs(x) + 1)

# Функция 6: |x| (модуль)
@check_type_decorator
def absolute(x):
    return abs(x)

# Список всех функций для меню
def get_functions():
    return {
        1: ("y = x²", square),
        2: ("y = x³", cube),
        3: ("y = sin(x)", sinus),
        4: ("y = e^x", exponential),
        5: ("y = log(|x|+1)", logarithm),
        6: ("y = |x|", absolute)
    }