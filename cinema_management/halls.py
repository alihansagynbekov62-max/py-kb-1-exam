def read_non_empty_str(prompt):
    """Запрашивает непустую строку, пока пользователь не введёт корректное значение."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Ошибка: значение не может быть пустым.")


def read_positive_int(prompt):
    """Запрашивает целое положительное число."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введите целое число.")
            continue
        if value <= 0:
            print("Ошибка: число должно быть больше нуля.")
            continue
        return value


def add_hall(halls):
    """Запрашивает данные зала, создаёт его и добавляет в список halls."""
    name = read_non_empty_str("Название зала: ")
    rows = read_positive_int("Количество рядов: ")
    seats_per_row = read_positive_int("Количество мест в ряду: ")

    hall = {
        "id": max((h["id"] for h in halls), default=0) + 1,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row,
    }
    halls.append(hall)
    print(f"Зал «{name}» добавлен (id={hall['id']}).")
    return hall


def show_halls(halls):
    """Выводит список залов и их вместимость."""
    if not halls:
        print("Залов пока нет. Добавьте первый зал.")
        return

    print("Список залов:")
    for hall in halls:
        capacity = hall["rows"] * hall["seats_per_row"]
        print(
            f"{hall['id']}. {hall['name']} — "
            f"{hall['rows']} рядов × {hall['seats_per_row']} мест, "
            f"вместимость: {capacity}"
        )


if __name__ == "__main__":
    halls = []
    show_halls(halls)
    add_hall(halls)
    show_halls(halls)
