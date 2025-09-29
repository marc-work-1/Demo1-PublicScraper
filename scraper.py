#scraper.py
#@author: Marc Companys Gasulla
#@version : 1.0

import requests
import csv
from bs4 import BeautifulSoup

#URL to scrape
URL = "https://quotes.toscrape.com/"

#output file to store de data
OUTPUT_FILE = "data/items.csv"

#scraping function
def scrap_info():
    data = []
    page = 1 #starting page
    limit = 50 #limit of elements

    while len(data) < limit:
        res = requests.get(f"{URL}page/{page}/")
        if res.status_code != 200:
            break

        soup = BeautifulSoup(res.text, "html.parser")
        for q in soup.select(".quote"):
            text = q.select_one(".text").get_text(strip=True)
            author = q.select_one(".author").get_text(strip=True)
            data.append({"text": text, "author": author})
            if len(data) >= limit:
                break
        page += 1

    return data

#saving to csv function
def save_csv(data):
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["text", "author"])
        writer.writeheader()
        writer.writerows(data)


#main function
if __name__ == "__main__":
    data = scrap_info()
    save_csv(data)
