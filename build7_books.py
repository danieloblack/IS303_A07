"""
Daniel Black A07
Book Market Analysis Pipeline

Inputs: books.toscrape.com, 3 pages of book listings
Processes: scrape book data, store in SQLite with Peewee,
           analyze with Pandas, create chart
Outputs: printed analysis, price_by_rating.png, books.db
"""

import requests
from bs4 import BeautifulSoup
from peewee import SqliteDatabase, Model, CharField, FloatField
import pandas as pd
import matplotlib.pyplot as plt
import time

db = SqliteDatabase("books.db")


class Book(Model):
    title = CharField(unique=True)
    price = FloatField()
    rating = CharField()

    class Meta:
        database = db


def scrape_books():
    books = []

    for page in range(1, 4):
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"
        if page == 1:
            url = "https://books.toscrape.com/index.html"

        response = requests.get(url)

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            book_cards = soup.find_all("article", class_="product_pod")

            for card in book_cards:
                title = card.h3.a["title"]
                price = card.find("p", class_="price_color").text
                price = price.replace("£", "").replace("Â", "")
                rating = card.p["class"][1]

                books.append([title, float(price), rating])

        time.sleep(1)

    return books


def store_books(books):
    for book in books:
        title = book[0]
        price = book[1]
        rating = book[2]

        exists = Book.select().where(Book.title == title).exists()

        if not exists:
            Book.create(title=title, price=price, rating=rating)


def analyze_books():
    data = []

    for book in Book.select():
        data.append([book.title, book.price, book.rating])

    df = pd.DataFrame(data, columns=["title", "price", "rating"])

    print("Book Market Analysis")
    print(f"Total books: {len(df)}")
    print(f"Average price: £{df['price'].mean():.2f}")
    print(f"Highest price: £{df['price'].max():.2f}")
    print(f"Lowest price: £{df['price'].min():.2f}")
    print(df.groupby("rating")["price"].mean())

    return df


def make_chart(df):
    chart_data = df.groupby("rating")["price"].mean()

    chart_data.plot(kind="bar")
    plt.title("Average Book Price by Rating")
    plt.xlabel("Rating")
    plt.ylabel("Average Price")
    plt.savefig("price_by_rating.png")
    plt.close()


def main():
    db.connect()
    db.create_tables([Book])

    books = scrape_books()
    store_books(books)
    df = analyze_books()
    make_chart(df)

    db.close()


main()