def caching_fibonacci():
    """Create a Fibonacci function with memoization.

    Returns:
        function: A fibonacci function that uses caching.
    """
    # Ініціалізація кешу
    cache = {}
    
    def fibonacci(n):
        if n in cache:  # Перевірка наявності в кеші
            return cache[n]
        elif n <= 0: # Базовий випадок
            return 0
        elif n == 1: # Базовий випадок
            cache[n] = 1
            return 1
        else: # Рекурсивний випадок з кешуванням
            cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
            return cache[n]
   
    return fibonacci

# Отримуємо функцію з кешем
fib = caching_fibonacci()

# Тестування функції
while True:
    input_num = int(input("Enter a positive integer to compute its Fibonacci number (or a negative integer to exit): "))
    if input_num < 0:
        break
    result = fib(input_num)
    print(f"The Fibonacci number at position {input_num} is: {result}")