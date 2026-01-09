import requests
from bs4 import BeautifulSoup

def scrape_data():
    url="https://quotes.toscrape.com"
    res=requests.get(url)
    soup=BeautifulSoup(res.text,"html.parser")

    quotes=soup.find_all("span",class_="text")
    authors=soup.find_all("small",class_="author")

    data=[]
    for q,a in zip(quotes,authors):
        data.append({
            "quote":q.text,
            "author":a.text
        })

    return data
