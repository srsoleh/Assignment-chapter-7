"""Generate a competitor book price report from books.json."""

from __future__ import annotations

import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).parent / "books.json"


def load_books(path: Path = DATA_FILE) -> list[dict]:
    """Load book records from a JSON file."""
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def book_count(books: list[dict]) -> int:
    """Return the total number of books."""
    return len(books)


def average_price(books: list[dict]) -> float:
    """Return the mean price across all books, or 0.0 for an empty list."""
    if not books:
        return 0.0
    return sum(book["price"] for book in books) / len(books)


def cheapest_book(books: list[dict]) -> dict | None:
    """Return the book with the lowest price, or None for an empty list."""
    if not books:
        return None
    return min(books, key=lambda book: book["price"])


def count_five_star_books(books: list[dict]) -> int:
    """Return the number of books with a 5-star rating."""
    return sum(1 for book in books if book["rating"] == 5)


def category_summary(books: list[dict]) -> dict[str, dict[str, int | float]]:
    """Return book count and average price for each category."""
    grouped: dict[str, list[dict]] = {}
    for book in books:
        grouped.setdefault(book["category"], []).append(book)

    return {
        category: {
            "count": len(items),
            "average_price": average_price(items),
        }
        for category, items in grouped.items()
    }


def format_report(books: list[dict]) -> str:
    """Format a customer-friendly price report from a list of books."""
    if not books:
        return "No books found in the dataset."

    summary = category_summary(books)
    total_books = book_count(books)
    overall_avg = average_price(books)
    cheapest = cheapest_book(books)
    five_stars = count_five_star_books(books)

    lines = [
        "Competitor Book Price Report",
        "============================",
        "",
        f"{'Category':<12} {'Books':>5} {'Average Price':>15}",
        f"{'-' * 12} {'-' * 5} {'-' * 15}",
    ]

    for category, stats in summary.items():
        lines.append(
            f"{category:<12} {stats['count']:>5} {'£' + format(stats['average_price'], '.2f'):>15}"
        )

    lines.extend(
        [
            f"{'-' * 12} {'-' * 5} {'-' * 15}",
            f"{'All':<12} {total_books:>5} {'£' + format(overall_avg, '.2f'):>15}",
            "",
            f"Cheapest book : {cheapest['title']} (£{cheapest['price']:.2f})",
            f"5-star books  : {five_stars}",
        ]
    )
    return "\n".join(lines)


def main(data_path: Path = DATA_FILE) -> int:
    """Load books.json and print the report, handling a missing file cleanly."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    try:
        books = load_books(data_path)
    except FileNotFoundError:
        print(
            f"Error: Could not find '{data_path.name}'.\n"
            "To generate it, collect the Travel, Mystery, and Science categories "
            "from books.toscrape.com into books.json (see README.md for instructions), "
            "then run `uv run python report.py` again."
        )
        return 1

    print(format_report(books))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
