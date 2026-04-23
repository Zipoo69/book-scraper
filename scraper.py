import requests
from bs4 import BeautifulSoup
import pandas as pd

RATING_MAP = {
    "One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5
}


def scrape_books():
    base_url = "https://books.toscrape.com/catalogue/"
    url = "https://books.toscrape.com/catalogue/page-1.html"

    books = []
    page = 1

    while url:
        print(f"Scraping page {page}...")
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        for book in soup.select("article.product_pod"):
            title = book.select_one("h3 a")["title"]
            price_raw = book.select_one("p.price_color").text.strip()
            price = float(price_raw.replace("Â£", "").replace("£", ""))
            rating_word = book.select_one("p.star-rating")["class"][1]
            rating = RATING_MAP.get(rating_word, 0)
            availability = book.select_one("p.availability").text.strip()

            books.append({
                "Title": title,
                "Price (£)": price,
                "Rating (1-5)": rating,
                "Availability": availability
            })

        next_btn = soup.select_one("li.next a")
        url = base_url + next_btn["href"] if next_btn else None
        page += 1

    return books


def save_to_excel(books):
    df = pd.DataFrame(books)
    df.to_excel("books.xlsx", index=False)
    print(f"Done! {len(df)} books saved to books.xlsx")


if __name__ == "__main__":
    books = scrape_books()
    save_to_excel(books)
