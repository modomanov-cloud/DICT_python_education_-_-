import requests
from bs4 import BeautifulSoup
import string
import os

pages = int(input())
article_type = input()

for page in range(1, pages + 1):
    url = f"https://www.nature.com/nature/articles?sort=PubDate&year=2022&page={page}"
    response = requests.get(url, headers={'Accept-Language': 'en-US,en;q=0.5'})
    soup = BeautifulSoup(response.content, 'html.parser')

    dir_name = f"Page_{page}"
    os.makedirs(dir_name, exist_ok=True)

    articles = soup.find_all('article')

    for article in articles:
        type_tag = article.find('span', {'data-test': 'article.type'})
        if type_tag and type_tag.text.strip() == article_type:
            link_tag = article.find('a', {'data-track-action': 'view article'})
            if link_tag:
                article_url = "https://www.nature.com" + link_tag['href']
                article_response = requests.get(article_url, headers={'Accept-Language': 'en-US,en;q=0.5'})
                article_soup = BeautifulSoup(article_response.content, 'html.parser')

                title = link_tag.text.strip()
                body = article_soup.find('div', {'class': lambda c: c and 'body' in c})

                if body:
                    translator = str.maketrans('', '', string.punctuation)
                    filename = title.translate(translator).replace(' ', '_') + '.txt'
                    filepath = os.path.join(dir_name, filename)

                    with open(filepath, 'wb') as f:
                        f.write(body.text.strip().encode('utf-8'))

print("Saved all articles.")