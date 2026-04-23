# 📚 Book Scraper

A Python web scraper that extracts data from [books.toscrape.com](https://books.toscrape.com) 
and exports it to a clean, structured Excel file.

## What it does
- Scrapes all 1000 books across 50 pages
- Extracts title, price, star rating and availability
- Converts rating from text to number (1–5)
- Exports clean data to Excel (.xlsx)

## Tech stack
- `requests` — fetching web pages
- `BeautifulSoup4` — parsing HTML
- `pandas` — data manipulation
- `openpyxl` — Excel export

## Output example

| Title | Price (£) | Rating (1-5) | Availability |
|---|---|---|---|
| A Light in the Attic | 51.77 | 3 | In stock |
| Tipping the Velvet | 53.74 | 1 | In stock |

## How to run

```bash
pip install requests beautifulsoup4 pandas openpyxl
python scraper.py
```