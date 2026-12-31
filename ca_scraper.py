"""Cached headlines for revision. Headlines are not auto-turned into MCQs: that yields wrong answers."""
import time, requests
from bs4 import BeautifulSoup
FEEDS=['https://www.gktoday.in/feed/']
_c={'t':0,'d':[]}
def headlines():
    if time.time()-_c['t']>3600:
        _c['t']=time.time()
        for u in FEEDS:
            try:
                s=BeautifulSoup(requests.get(u,timeout=4,headers={'User-Agent':'Mozilla/5.0'}).content,'html.parser')
                _c['d']=[i.title.get_text(strip=True) for i in s.find_all('item')[:8]] or _c['d']
            except Exception: pass
    return _c['d']
