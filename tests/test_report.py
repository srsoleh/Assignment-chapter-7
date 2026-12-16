"""Unit tests for the book price report calculations."""

from pathlib import Path

from report import (
    average_price,
    book_count,
    category_summary,
    cheapest_book,
    count_five_star_books,
    main,
)

SAMPLE_BOOKS = [
    {
        "title": "Mountain Trails",
        "category": "Travel",
        "price": 20.00,
        "rating": 5,
        "in_stock": True,
    },
    {
        "title": "City Walks",
        "category": "Travel",
        "price": 30.00,
        "rating": 3,
        "in_stock": True,
    },
    {
        "title": "The Hidden Clue",
        "category": "Mystery",
        "price": 12.50,
        "rating": 4,
        "in_stock": True,
    },
    {
        "title": "Quantum Basics",
        "category": "Science",
        "price": 40.00,
        "rating": 5,
        "in_stock": False,
    },
]


def test_book_count_and_average_price():
    assert book_count(SAMPLE_BOOKS) == 4
    assert average_price(SAMPLE_BOOKS) == 25.625


def test_cheapest_book():
    cheapest = cheapest_book(SAMPLE_BOOKS)
    assert cheapest is not None
    assert cheapest["title"] == "The Hidden Clue"
    assert cheapest["price"] == 12.50


def test_count_five_star_books():
    assert count_five_star_books(SAMPLE_BOOKS) == 2


def test_count_five_star_books_with_no_five_star_books():
    books_without_five_stars = [
        {
            "title": "Quiet Streets",
            "category": "Mystery",
            "price": 15.00,
            "rating": 4,
            "in_stock": True,
        },
        {
            "title": "Lab Notes",
            "category": "Science",
            "price": 22.00,
            "rating": 2,
            "in_stock": True,
        },
    ]
    assert count_five_star_books(books_without_five_stars) == 0


def test_category_summary():
    summary = category_summary(SAMPLE_BOOKS)
    assert summary == {
        "Travel": {"count": 2, "average_price": 25.00},
        "Mystery": {"count": 1, "average_price": 12.50},
        "Science": {"count": 1, "average_price": 40.00},
    }


def test_missing_books_file_prints_message(tmp_path: Path, capsys):
    missing_file = tmp_path / "books.json"
    exit_code = main(data_path=missing_file)
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "Could not find 'books.json'" in captured.out
    assert "Traceback" not in captured.out
    assert "Traceback" not in captured.err
