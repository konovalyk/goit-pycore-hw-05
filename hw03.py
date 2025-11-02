import sys
import re

def parse_log_line(line: str) -> dict:
    """
    Парсить рядок журналу і повертає словник з ключовими елементами.
    Формат: '2024-01-22 08:30:01 INFO User logged in successfully.'

    Args:
        line (str): Рядок журналу для парсингу.

    Returns:
        dict: Словник з ключовими елементами журналу.
    """
    # Регулярний вираз для парсингу: дата час рівень повідомлення
    pattern = r'^(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) (\w+) (.+)$'
    match = re.match(pattern, line.strip())
    
    if not match:
        return {}
    
    date, time, log_level, message = match.groups()
    
    return {
        "date": date,
        "time": time,
        "log_level": log_level.upper(),
        "message": message
    }

def load_logs(file_path: str) -> list:
    """
    Завантажує журнал з файлу і повертає список розпарсених рядків.

    Args:
        file_path (str): Шлях до файлу журналу.

    Returns:
        list: Список розпарсених рядків журналу.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            # Використовуємо функціональний підхід - filter для відсіювання порожніх результатів
            return list(filter(None, [parse_log_line(line) for line in file]))
    except FileNotFoundError:
        print(f"Помилка: Файл '{file_path}' не знайдено.")
        return []
    except Exception as e:
        print(f"Помилка при читанні файлу: {e}")
        return []

def filter_logs_by_level(logs: list, level: str) -> list:
    """
    Фільтрує журнал за вказаним рівнем логування.

    Args:
        logs (list): Список розпарсених рядків журналу.
        level (str): Рівень логування для фільтрації.

    Returns:
        list: Відфільтрований список рядків журналу.
    """
    # Використовуємо функцію filter з lambda (функціональне програмування)
    return list(filter(lambda log: log.get("log_level") == level.upper(), logs))

def count_logs_by_level(logs: list) -> dict:
    """
    Підраховує кількість рядків журналу для кожного рівня логування.

    Args:
        logs (list): Список розпарсених рядків журналу.

    Returns:
        dict: Словник з підрахунком рядків за рівнями логування.
    """
    level_count = {}
    for log in logs:
        level = log.get("log_level")
        if level:
            level_count[level] = level_count.get(level, 0) + 1
    return level_count

def display_log_counts(counts: dict):
    """
    Відображає підрахунок рядків журналу у вигляді таблиці.

    Args:
        counts (dict): Словник з підрахунком рядків за рівнями логування.
    """
    print("--------------------------------")
    print("| Рівень логування | Кількість |")
    print("|------------------|-----------|")
    for level, count in counts.items():
        print(f"| {level:<16} | {count}         |")
    print("--------------------------------")

def main():
    """
    Основна функція для запуску скрипту аналізу логів.
    """
    if len(sys.argv) < 2:
        print("Використання: python hw03.py <шлях_до_файлу_логів> [рівень_логування]")
        sys.exit(1)
    
    file_path = sys.argv[1]
    level_filter = sys.argv[2].upper() if len(sys.argv) > 2 else None
    
    # Завантажуємо логи
    logs = load_logs(file_path)
    if not logs:
        return
    
    # Підраховуємо кількість записів за рівнями
    counts = count_logs_by_level(logs)
    
    # Виводимо статистику
    display_log_counts(counts)
    
    # Якщо вказано рівень фільтрації, показуємо деталі
    if level_filter:
        filtered_logs = filter_logs_by_level(logs, level_filter)
        if filtered_logs:
            print(f"\nДеталі логів для рівня '{level_filter}':")
            for log in filtered_logs:
                print(f"{log['date']} {log['time']} - {log['message']}")
        else:
            print(f"\nЗаписів рівня '{level_filter}' не знайдено.")

if __name__ == "__main__":
    main()
