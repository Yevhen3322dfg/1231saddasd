import requests
from bs4 import BeautifulSoup

base_url = "http://books.toscrape.com/catalogue/page-{}.html"
titles = []

for page in range(1, 51):
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("h3")
    for book in books:
        titles.append(book.find("a")["title"])


for t in titles:
    print(t)

print("\nВсього книг:", len(titles))
