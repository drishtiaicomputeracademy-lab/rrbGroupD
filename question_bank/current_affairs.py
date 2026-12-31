"""Web scraping (RSS) + Hindi अनुवाद. python current_affairs.py"""
import json, requests
from bs4 import BeautifulSoup
from translate import to_hindi
FEEDS=['https://www.gktoday.in/feed/','https://currentaffairs.adda247.com/feed/']
def fetch(n=20):
    out=[]
    for url in FEEDS:
        try:
            r=requests.get(url,timeout=10,headers={'User-Agent':'Mozilla/5.0'}); r.raise_for_status()
            for i in BeautifulSoup(r.content,'xml').find_all('item')[:n]:
                brief=BeautifulSoup(i.description.text if i.description else '','html.parser').get_text(' ',strip=True)[:300]
                out.append(dict(title=to_hindi(i.title.text.strip()),brief=to_hindi(brief),link=i.link.text.strip(),date=i.pubDate.text if i.pubDate else ''))
        except Exception as e: print('नहीं खुला:',url,e)
    return out
if __name__=='__main__':
    data=fetch()
    if data: json.dump(data,open('current_affairs.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(len(data),'खबरें')
