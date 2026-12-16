# Book tracker

Scrapes books.toscrape.com with the Firecrawl MCP server and reports on prices.

## Common commands
- Run the report: `uv run python report.py`
- Run the tests: `uv run pytest`

## Project structure
- `books.json`: Cleaned book data scraped from the Travel, Mystery, and Science categories on `books.toscrape.com`.
- `report.py`: Reads `books.json` and prints a summary price report without calling Firecrawl or an LLM.
- `tests/test_report.py`: Unit tests for the report calculation functions.

## Data format (`books.json`)
A JSON list of objects, each with exactly five keys:
- `title` (string): Full book title (never truncated with `...`).
- `category` (string): Category name (`"Travel"`, `"Mystery"`, or `"Science"`).
- `price` (number): Price in pounds as a float (e.g. `10.01`).
- `rating` (integer): Star rating from `1` to `5`.
- `in_stock` (boolean): `true` if in stock, `false` otherwise.

## Rules
- Only scrape books.toscrape.com.
- Map before you scrape. Never crawl the whole site; ask me first.
- Prices are numbers in pounds, never strings.
- Never print, log or save the Firecrawl API key.
