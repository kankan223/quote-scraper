# Quote Scraper

A command-line web scraper built with Python that extracts quotes and authors from [Quotes to Scrape](https://quotes.toscrape.com/) and exports the collected data to CSV.

## Features

- Scrapes multiple pages
- Extracts quotes and author names
- Exports structured data to CSV
- Configurable page count and output filename
- HTTP connection reuse with `requests.Session`
- Automatic retries for temporary HTTP failures
- Exponential retry backoff
- Command-line input validation
- Per-page error handling

## Tech Stack

- Python
- Requests
- BeautifulSoup4
- urllib3
- argparse
- CSV

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd quote-scraper
```

Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run with the default configuration:

```bash
python scraper.py
```

Scrape a specific number of pages:

```bash
python scraper.py --pages 5
```

Choose the output file:

```bash
python scraper.py --pages 5 --output quotes.csv
```

View available options:

```bash
python scraper.py --help
```

## Example Output

```csv
quote,author
"The world as we have created it is a process of our thinking...",Albert Einstein
"It is our choices, Harry, that show what we truly are...",J.K. Rowling
```

## How It Works

The scraper follows a simple data pipeline:

```text
HTTP Request
     ↓
HTML Response
     ↓
BeautifulSoup Parser
     ↓
Quote + Author Extraction
     ↓
Structured Python Data
     ↓
CSV Export
```

HTTP requests use a persistent session with retry handling for temporary server errors such as `429`, `500`, `502`, `503`, and `504`.

## Future Improvements

- Automatic pagination detection
- Logging
- Configurable URLs and selectors
- Additional export formats
- Automated tests

## Disclaimer

This project uses Quotes to Scrape, a website designed for practicing web scraping. When adapting the scraper to other websites, respect their terms of service, robots policies, and applicable rate limits.