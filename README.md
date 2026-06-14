# Build 7 Book Market Pipeline

# Overview

This project scrapes book data from Books to Scrape and creates a complete data pipeline.

# Features

* Scrapes book data from 3 pages
* Stores data in SQLite using Peewee
* Analyzes data using Pandas
* Uses a groupby operation
* Creates and saves a matplotlib chart
* Prints summary statistics

# Files

* build7_books.py
* analysis.txt
* books.db
* price_by_rating.png
* README.md

# Required Packages

pip install requests beautifulsoup4 peewee pandas matplotlib

# Run the program 

python build7_books.py

# Output 

The program creates:

 books.db
 price_by_rating.png

The program also prints analysis results to the terminal.
