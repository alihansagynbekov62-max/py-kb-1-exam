def add_movie(movies):
    title = input("Введите название фильма: ").strip()
    if not title:
        print("Ошибка: название фильма не может быть пустым.")
        return

    genre = input("Введите жанр фильма: ").strip()
    if not genre:
        print("Ошибка: жанр не может быть пустым.")
        return

    try:
        duration = int(input("Введите длительность (в минутах): "))
    except ValueError:
        print("Ошибка: длительность должна быть целым числом.")
        return

    if duration <= 0:
        print("Ошибка: длительность должна быть больше нуля.")
        return

    movie_id = len(movies) + 1
    movie = {
        "id": movie_id,
        "title": title,
        "genre": genre,
        "duration": duration,
    }
    movies.append(movie)
    print(f"Фильм «{title}» (ID: {movie_id}) добавлен.")


def show_movies(movies):
    if not movies:
        print("Список фильмов пуст.")
        return

    print("\n=== Список фильмов ===")
    for movie in movies:
        print(
            f"ID: {movie['id']} | {movie['title']} | "
            f"Жанр: {movie['genre']} | Длительность: {movie['duration']} мин."
        )
