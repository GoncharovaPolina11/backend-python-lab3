"""
Модуль с примерами функций, лямбда-выражений и замыканий.
Каждая конструкция реализована отдельно согласно требованиям задания.
"""


# 1. Функция без параметров
def get_greeting() -> str:
    """
    Возвращает строку-приветствие.
    """
    return "Welcome to the system"


# 2. Функция с параметром
def calculate_square(number: int) -> int:
    """
    Возвращает квадрат переданного числа.
    """
    return number * number


# 3. Функция с параметром по умолчанию
def calculate_discount(price: float, percent: float = 10.0) -> float:
    """
    Вычисляет цену со скидкой.
    Если процент не передан, используется значение 10%.
    """
    return price - (price * percent / 100)


# 4. Функция с несколькими типизированными параметрами
def calculate_sum(a: int, b: int) -> int:
    """
    Возвращает сумму двух целых чисел.
    """
    return a + b


# 5. Функция с неопределённым количеством позиционных аргументов (args)
def calculate_total(*numbers: float) -> float:
    """
    Принимает произвольное количество чисел
    и возвращает их сумму.
    """
    total: float = 0
    for number in numbers:
        total += number
    return total


# 6. Функция с неопределённым количеством именованных аргументов (kwargs)
def build_user_profile(**data: str) -> dict:
    """
    Принимает произвольный набор именованных параметров
    и возвращает их в виде словаря.
    """
    return data


# 7. Функция, вызывающая другую функцию
def calculate_square_sum(a: int, b: int) -> int:
    """
    Вызывает функцию calculate_square внутри себя
    и возвращает сумму квадратов двух чисел.
    """
    first: int = calculate_square(a)
    second: int = calculate_square(b)
    return first + second


# 8. Функции, принимающие функцию как параметр (3 примера)
def apply_operation(a: int, b: int, operation) -> int:
    """
    Принимает функцию operation и применяет её к двум числам.
    """
    return operation(a, b)


def transform_value(value: int, transformer) -> int:
    """
    Принимает функцию transformer и применяет её к одному значению.
    """
    return transformer(value)


def execute_action(action) -> str:
    """
    Принимает функцию без параметров и вызывает её.
    """
    return action()


# 9. Функции с локальными функциями (2 примера)
def calculate_tax(amount: float) -> float:
    """
    Внутри объявляется локальная функция для получения ставки налога.
    """

    def get_tax_rate() -> float:
        return 0.2

    return amount * get_tax_rate()


def generate_message(name: str) -> str:
    """
    Внутри объявляется локальная функция для форматирования имени.
    """

    def format_name() -> str:
        return name.capitalize()

    return f"Hello, {format_name()}"


# 10. Лямбда без параметров
lambda_no_params = lambda: "Lambda executed"  # noqa: E731


# 11. Лямбда с параметрами
lambda_with_params = lambda x, y: x * y  # noqa: E731


# 12. Функция, принимающая лямбда-выражение
def apply_lambda(value: int, func) -> int:
    """
    Принимает лямбду и вызывает её внутри себя.
    """
    return func(value)


# 13. Замыкания (3 примера)
def create_multiplier(factor: int):
    """
    Возвращает функцию, которая умножает число на factor.
    """

    def multiply(number: int) -> int:
        return number * factor  # factor берётся из внешней области видимости

    return multiply


def create_counter():
    """
    Возвращает функцию-счётчик.
    """

    count: int = 0

    def increment() -> int:
        nonlocal count
        count += 1
        return count

    return increment


def create_power_function(power: int):
    """
    Возвращает функцию возведения числа в степень power.
    """

    def calculate(number: int) -> int:
        return number ** power

    return calculate
