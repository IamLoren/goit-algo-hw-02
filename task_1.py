"""
Завдання 1: Система обробки заявок у сервісному центрі
Використання черги (Queue) для імітації приймання та обробки заявок.
"""

from queue import Queue


def generate_request(queue, request_id):
    # Створюємо нову заявку
    request = f"Заявка #{request_id}"
    # Додаємо заявку до черги
    queue.put(request)
    print(f"Додано до черги: {request}")
    return request_id + 1


def process_request(queue):
    # Перевіряємо, чи черга не пуста
    if not queue.empty():
        # Видаляємо заявку з черги
        request = queue.get()
        # Обробляємо заявку
        print(f"Обробка: {request}")
    else:
        # Виводимо повідомлення, що черга пуста
        print("Черга пуста")


# Головний цикл програми
if __name__ == "__main__":
    # Створюємо чергу заявок
    queue = Queue()
    request_id = 1

    # Поки користувач не вийде з програми
    while True:
        print("\n1 - Створити заявку")
        print("2 - Обробити заявку")
        print("3 - Вийти")
        choice = input("Виберіть дію: ")

        if choice == "1":
            # Виконуємо generate_request() для створення нових заявок
            request_id = generate_request(queue, request_id)
        elif choice == "2":
            # Виконуємо process_request() для обробки заявок
            process_request(queue)
        elif choice == "3":
            print("До побачення!")
            break
        else:
            print("Невірний вибір!")
