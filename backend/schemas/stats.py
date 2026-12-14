from pydantic import BaseModel


class StatsTotals(BaseModel):
    """Общее количество записей в основных таблицах."""

    books: int
    authors: int
    reviews: int
    users: int
    favorites: int


class GenreBooksCount(BaseModel):
    """Количество книг в жанре."""

    genre_id: int
    genre: str
    books_count: int


class StatsRead(BaseModel):
    """Общая статистика библиотеки."""

    totals: StatsTotals
    avg_rating: float | None
    books_by_genre: list[GenreBooksCount]


class TopBookRead(BaseModel):
    """Книга в отчёте о популярности."""

    book_id: int
    title: str
    favorites_count: int
