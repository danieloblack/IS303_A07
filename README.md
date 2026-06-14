# Build 7 Book Market Pipeline
Overview:
This project is scraping data from Books to Scrape and creates the complete data pipline.

#Features: 
Scrapes book data from 3 pages
Stores data in SqLite using Peewee
Analyzes data using Pandas
Uses a groupby operation
Creates and saves a matplotlib chart
Prints summary stats.

#Files:
build7_books.py
analysis.txt
books.db
price_by_rating.png
README.md

#Required Packages
pip install requests beautifulsoup4 peewee pandas matplotlib

#Run the program
python build7_books.py

#Output
The program creates:
books.db
price_by_rating.png when ran

It also prints analysis results when ran in terminal. 