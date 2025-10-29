import re

def generator_numbers(text: str):
    """
    Генератор, який витягує всі дійсні числа з тексту.   

    Args:
        text (str): Вхідний текст для пошуку чисел.  

    Yields:
        float: Знайдені числа у форматі float.
    """
    # Використовуємо регулярний вираз для знаходження чисел, відокремлених пробілами
    # \b забезпечує, що числа чітко відокремлені від інших символів
    pattern = r'\b\d+[.,]\d+\b|\b\d+\b'
    matches = re.findall(pattern, text)
    
    for match in matches:
        # Замінюємо коми на крапки для правильного перетворення у float
        normalized_match = match.replace(',', '.')
        yield float(normalized_match)


def sum_profit(text: str, generator: callable) -> float:
    """
    Обчислює загальну суму всіх чисел у тексті, використовуючи генератор.

    Args:
        text (str): Вхідний текст для пошуку чисел.
        generator (callable): Функція-генератор для витягування чисел. 

    Returns:
        float: Сума всіх знайдених чисел.
    """
    total = 0.0
    for number in generator(text):
        total += number
    return total
text = """
    Загальний дохід працівника складається з декількох частин:
    1000.01 як основний дохід,
    доповнений додатковими надходженнями 27.45 і 324.00 доларів.
   """
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")