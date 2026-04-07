import requests
from bs4 import BeautifulSoup

# response = requests.get(url)
# print(response.text)

with open("articles.html", "r", encoding="utf-8") as f:
    contenu = f.read()
# print(contenu)


soup = BeautifulSoup(contenu, "html.parser")
articles = soup.find_all("article")
for article in articles:
    print(article)
titre = soup.find("h1")
print(titre.text)