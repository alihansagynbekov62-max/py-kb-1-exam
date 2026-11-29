def add_session(sessions, movies, halls):
    if not movies:
        print("Ошибка: список фильмов пуст. Невозможно создать сеанс.")
        return
    if not halls:
        print("Ошибка: список залов пуст. Невозможно создать сеанс.")
        return

    print("\nДоступные фильмы:")
    for movie in movies:
        title = movie.get("title", movie.get("name", "Без названия"))
        print(f"ID: {movie['id']} — {title}")

    print("\nДоступные залы:")
    for hall in halls:
        name = hall.get("name", hall.get("title", f"Зал {hall['id']}"))
        print(f"ID: {hall['id']} — {name}")

    try:
        movie_id = int(input("\nВведите ID фильма: ").strip())
        hall_id = int(input("Введите ID зала: ").strip())
    except ValueError:
        print("Ошибка: ID должен быть целым числом.")
        return

    if not any(m["id"] == movie_id for m in movies):
        print(f"Ошибка: фильм с ID {movie_id} не найден.")
        return

    if not any(h["id"] == hall_id for h in halls):
        print(f"Ошибка: зал с ID {hall_id} не найден.")
        return

    date = input("Введите дату сеанса (например, 2026-12-01): ").strip()
    if not date:
        print("Ошибка: дата не может быть пустой.")
        return

    time = input("Введите время сеанса (например, 18:30): ").strip()
    if not time:
        print("Ошибка: время не может быть пустым.")
        return

    new_id = max((s["id"] for s in sessions), default=0) + 1

    new_session = {
        "id": new_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time
    }

    sessions.append(new_session)
    print(f"Сеанс успешно добавлен (ID: {new_id}).")


def show_sessions(sessions, movies, halls):
    if not sessions:
        print("Расписание сеансов пусто.")
        return

    movie_map = {
        m["id"]: m.get("title", m.get("name", "Неизвестный фильм"))
        for m in movies
    }
    hall_map = {
        h["id"]: h.get("name", h.get("title", f"Зал {h['id']}"))
        for h in halls
    }

    print("\n--- Расписание сеансов ---")
    for session in sessions:
        movie_title = movie_map.get(session["movie_id"], f"Фильм ID:{session['movie_id']}")
        hall_name = hall_map.get(session["hall_id"], f"Зал ID:{session['hall_id']}")
        print(
            f"[{session['id']}] {movie_title} | Зал: {hall_name} | "
            f"Дата: {session['date']} | Время: {session['time']}"
        )
