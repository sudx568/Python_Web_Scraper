import requests
from bs4 import BeautifulSoup
import csv
import time

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

all_books = []

for page in range(1, 3):  # Scrapes first 2 pages

    try:

        url = base_url.format(page)

        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            print("Failed to fetch page", page)
            continue

        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:

            title = book.h3.a.get("title", "N/A")

            price_tag = book.find("p", class_="price_color")
            price = price_tag.text if price_tag else "N/A"

            rating_tag = book.find("p")
            rating = rating_tag.get("class")[1] if rating_tag else "N/A"

            link = book.h3.a.get("href", "N/A")

            all_books.append([
                title,
                price,
                rating,
                link
            ])

        print("Page", page, "Scraped")

        time.sleep(2)

    except requests.exceptions.RequestException:

        print("Connection Error")

with open("books.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Title",
        "Price",
        "Rating",
        "URL"
    ])

    writer.writerows(all_books)

print("Data Saved ")