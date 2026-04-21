import requests
import urllib3
from bs4 import BeautifulSoup
import firebase_admin
from firebase_admin import credentials, firestore

# 初始化 Firebase
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
url = "http://www.atmovies.com.tw/movie/next/"
Data = requests.get(url)
Data.encoding = "utf-8"

sp = BeautifulSoup(Data.text, "html.parser")
result = sp.select(".filmListAllX li")
lastUpdate = sp.find("div", class_="smaller09").text[5:]

info = ""
for item in result:
    picture = item.find("img").get("src").replace(" ", "")
    title = item.find("div", class_="filmtitle").text
    movie_id = item.find("div", class_="filmtitle").find("a").get("href").replace("/", "").replace("movie", "")
    hyperlink = "http://www.atmovies.com.tw" + item.find("div", class_="filmtitle").find("a").get("href")
    
    show = item.find("div", class_="runtime").text.replace("上映日期：", "").replace("片長：", "").replace("分", "")
    showDate = show[0:10]
    showLength = show[13:]

    info += "\n" + title + "\n" + hyperlink + "\n\n" + show

    doc = {
        "title": title,
        "picture": picture,
        "hyperlink": hyperlink,
        "showDate": showDate,
        "showLength": showLength,
        "lastUpdate": lastUpdate
    }

    doc_ref = db.collection("電影").document(movie_id)
    doc_ref.set(doc)

print(info)