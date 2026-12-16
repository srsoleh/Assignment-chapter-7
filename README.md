# Book Tracker

A competitor price tracking project for a bookshop owner. It stores clean, verified book data scraped from three categories (**Travel**, **Mystery**, and **Science**) on [books.toscrape.com](https://books.toscrape.com) in `books.json`, and provides a Python report script (`report.py`) that can be re-run any time the data is updated — with no API keys or external calls required.

## Running the report

No API key or setup steps are needed beyond `uv`:

```bash
uv run python report.py
```

Example output:

```text
Competitor Book Price Report
============================

Category     Books   Average Price
------------ ----- ---------------
Travel          11          £39.79
Mystery         32          £31.72
Science         14          £33.09
------------ ----- ---------------
All             57          £33.61

Cheapest book : The Origin of Species (£10.01)
5-star books  : 8
```

If `books.json` is missing, `report.py` exits cleanly with a helpful message instead of a traceback.

## Running the tests

```bash
uv run pytest
```

The test suite in `tests/test_report.py` tests the calculation functions on a small fixture list of books (including a case with no 5-star books) as well as missing-file handling.

## Collecting the data again

1. Set your Firecrawl API key in your shell environment (never commit it to a file):
   ```bash
   export FIRECRAWL_API_KEY="fc-your-key-here"
   ```
2. Add the Firecrawl MCP server to Claude Code in local scope:
   ```bash
   claude mcp add firecrawl -e FIRECRAWL_API_KEY="$FIRECRAWL_API_KEY" -- npx -y firecrawl-mcp
   ```
3. Start Claude Code (`claude`), map `https://books.toscrape.com` first to locate the category URLs:
   - Travel: `https://books.toscrape.com/catalogue/category/books/travel_2/index.html`
   - Mystery: `https://books.toscrape.com/catalogue/category/books/mystery_3/index.html` (and `page-2.html`)
   - Science: `https://books.toscrape.com/catalogue/category/books/science_22/index.html`
4. Scrape all pages for those three categories and save the results to `books.json` as a list of objects with keys `title` (full string), `category` (string), `price` (float in GBP), `rating` (integer `1`–`5`), and `in_stock` (boolean).

## Data verification (Requirement 4)

Each category page on `books.toscrape.com` was checked against `books.json`:

### Book counts per category
| Category | Website pages | Website count | `books.json` count | Match |
| --- | --- | ---: | ---: | --- |
| Travel | 1 | 11 | 11 | Yes |
| Mystery | 2 (`index.html`, `page-2.html`) | 32 | 32 | Yes |
| Science | 1 | 14 | 14 | Yes |
| **Total** | **4** | **57** | **57** | **Yes** |

### Field-by-field spot check (3 books per category)

**Travel**
1. `It's Only the Himalayas` — `category`: `"Travel"`, `price`: `45.17`, `rating`: `2`, `in_stock`: `true`
2. `Full Moon over Noah’s Ark: An Odyssey to Mount Ararat and Beyond` — `category`: `"Travel"`, `price`: `49.43`, `rating`: `4`, `in_stock`: `true`
3. `See America: A Celebration of Our National Parks & Treasured Sites` — `category`: `"Travel"`, `price`: `48.87`, `rating`: `3`, `in_stock`: `true`

**Mystery**
1. `Sharp Objects` — `category`: `"Mystery"`, `price`: `47.82`, `rating`: `4`, `in_stock`: `true`
2. `In a Dark, Dark Wood` — `category`: `"Mystery"`, `price`: `19.63`, `rating`: `1`, `in_stock`: `true`
3. `The Past Never Ends` — `category`: `"Mystery"`, `price`: `56.5`, `rating`: `4`, `in_stock`: `true`

**Science**
1. `The Most Perfect Thing: Inside (and Outside) a Bird's Egg` — `category`: `"Science"`, `price`: `42.96`, `rating`: `4`, `in_stock`: `true`
2. `Immunity: How Elie Metchnikoff Changed the Course of Modern Medicine` — `category`: `"Science"`, `price`: `57.36`, `rating`: `5`, `in_stock`: `true`
3. `Sorting the Beef from the Bull: The Science of Food Fraud Forensics` — `category`: `"Science"`, `price`: `44.74`, `rating`: `4`, `in_stock`: `true`

### Issues checked and fixed
- **Truncated titles**: On the category listing pages, long titles are visually truncated with `...` (for example, `Full Moon over Noah’s Ark...`). Verified that all 57 entries in `books.json` use the full title from the anchor `title` attribute with zero truncated titles.
- **Pagination**: Confirmed that Mystery spans two pages (20 books on page 1 and 12 books on page 2) so all 32 Mystery books are included.
- **Types and schema**: Verified every object has the exact five keys (`title`, `category`, `price`, `rating`, `in_stock`), prices are numeric floats in pounds (never strings like `"£45.17"`), ratings are integers from `1` to `5`, and `in_stock` is a boolean.
