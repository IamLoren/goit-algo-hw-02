"""
Завдання 2: Перевірка паліндрому за допомогою двосторонньої черги (deque)
Програма перевіряє, чи є заданий рядок паліндромом.
"""

from collections import deque


def is_palindrome(text):
    # Видаляємо пробіли та перетворюємо на нижній регістр
    text = text.replace(" ", "")
    text = text.lower()

    # Створюємо двосторонню чергу та додаємо всі символи
    char_deque = deque()
    for char in text:
        char_deque.append(char)

    # Порівнюємо символи з обох кінців
    while len(char_deque) > 1:
        # Видаляємо символ зліва
        left_char = char_deque.popleft()
        # Видаляємо символ справа
        right_char = char_deque.pop()

        # Якщо символи не співпадають, це не паліндром
        if left_char != right_char:
            return False

    # Якщо всі символи співпали, рядок є паліндромом
    return True


# Головна програма
if __name__ == "__main__":
    text = input("Введіть рядок для перевірки: ")

    if is_palindrome(text):
        print(f"'{text}' - це паліндром!")
    else:
        print(f"'{text}' - це НЕ паліндром.")
