import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import csv
import argparse

def fetch_page(session, url):
    response = session.get(url, timeout = 10)
    response.raise_for_status()

    return response.text

def parse_quotes(html):
    soup = BeautifulSoup(html, 'html.parser')    
    quotes = soup.find_all("div", class_ = "quote")

    data = []

    for quote in quotes:
        text = quote.find("span", class_ = "text").get_text(strip = True)
        author = quote.find("small", class_ = "author").get_text(strip = True)

        data.append({
            "quote": text,
            "author": author
        })

    return data

def save_csv(data, filename):
    with open(filename, 'w', newline = '', encoding = 'utf-8') as file:
        writer = csv.DictWriter(
            file,
            fieldnames = ["quote", "author"]
        )

        writer.writeheader()
        writer.writerows(data)

def positive_num(value):
    try:
        number = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"'{value}' must be an integer"
        )
    
    if number <= 0:
        raise argparse.ArgumentTypeError(
            "number of pages must be greater than 0"
        )
    
    return number

def csv_filename(name):
    if not name.lower().endswith(".csv"):
        raise argparse.ArgumentTypeError(
            "output filename must end with .csv"
        )
    
    return name

def parse_arguments():
    parser = argparse.ArgumentParser(
        prog = "quote-scraper",
        description =(
            "Scrape quotes and authors from Quotes to Scrape "
            "and export the collected data to a CSV file."
        ),
        epilog=(
            "Example: python scraper.py --pages 5 --output quotes.csv"
        )
    )

    parser.add_argument(
        "-p",
        "--pages",
        type=positive_num,
        default=10,
        metavar="N",
        help="number of pages to scrape (default: 10)"
    )

    parser.add_argument(
        "-o",
        "--output",
        type=csv_filename,
        default = "output.csv",
        metavar="FILE",
        help="CSV output filename (default: output.csv)"
    )

    return parser.parse_args()


def main():
    args = parse_arguments()

    page_count = args.pages
    output_file = args.output

    data = []

    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"]
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)
    session = requests.Session()
    session.mount("https://", adapter)
    session.mount("http://", adapter)

    session.headers.update({
        "User-Agent": "PythonScraper/1.0"
    })

    for page in range(1, page_count + 1):
        url = f"https://quotes.toscrape.com/page/{page}/"
    
        print(f"Scraping page {page}...")        

        try:
            html = fetch_page(session, url)
            page_data = parse_quotes(html)
            data.extend(page_data)

            print(f"Found {len(page_data)} quotes.")
        except requests.RequestException as error:
            print(f"Request Exception error at page {page}: {error}")
        except Exception as error:
            print(f"Error at page {page}: {error}")

    save_csv(data, filename=output_file)   
    print(f"\nScraping complete.")
    print(f"Total records: {len(data)}")
    print(f"Saved to: {output_file}")   


if __name__ == "__main__":
    main()