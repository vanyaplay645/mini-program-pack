import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"


def load_tasks():
    """Загружает задачи из файла."""
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def save_tasks(tasks):
    """Сохраняет задачи в файл."""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def show_tasks(tasks):
    """Выводит список задач."""
    if not tasks:
        print("\n📭 Список задач пуст.\n")
        return

    print("\n" + "=" * 60)
    print(f"{'№':<4}{'Статус':<10}{'Задача':<30}{'Создано':<20}")
    print("-" * 60)
    for i, task in enumerate(tasks, 1):
        status = "✅" if task["done"] else "⬜"
        title = task["title"]
        if len(title) > 27:
            title = title[:27] + "..."
        print(f"{i:<4}{status:<10}{title:<30}{task['created']:<20}")
    print("=" * 60 + "\n")


def add_task(tasks):
    """Добавляет новую задачу."""
    title = input("Введите задачу: ").strip()
    if not title:
        print("❌ Задача не может быть пустой.\n")
        return
    tasks.append({
        "title": title,
        "done": False,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
    })
    save_tasks(tasks)
    print(f"✅ Задача добавлена: {title}\n")


def toggle_task(tasks):
    """Переключает статус выполнения задачи."""
    show_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Номер задачи для переключения статуса: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = not tasks[num - 1]["done"]
            save_tasks(tasks)
            status = "выполнена" if tasks[num - 1]["done"] else "не выполнена"
            print(f"🔄 Задача отмечена как {status}.\n")
        else:
            print("❌ Неверный номер.\n")
    except ValueError:
        print("❌ Введите число.\n")


def delete_task(tasks):
    """Удаляет задачу."""
    show_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Номер задачи для удаления: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"🗑️  Удалено: {removed['title']}\n")
        else:
            print("❌ Неверный номер.\n")
    except ValueError:
        print("❌ Введите число.\n")


def main():
    tasks = load_tasks()
    menu = (
        "\n===== 📝 To-Do List Manager =====\n"
        "1. Показать задачи\n"
        "2. Добавить задачу\n"
        "3. Отметить выполненной / снять отметку\n"
        "4. Удалить задачу\n"
        "5. Выход\n"
        "Выберите действие: "
    )

    while True:
        choice = input(menu).strip()
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            toggle_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("👋 До встречи!")
            break
        else:
            print("❌ Неверный выбор. Попробуйте снова.\n")


if __name__ == "__main__":
    main()


# MADE WITH AI!