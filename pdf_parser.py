"""python pdf_parser.py book.pdf math --topic Percentage --start-page 20 --end-page 40
pip install -r requirements-parser.txt ; also install Tesseract (hin+eng) and Poppler."""
import argparse, json, re
from pypdf import PdfReader
p=argparse.ArgumentParser(); p.add_argument('pdf'); p.add_argument('bank',choices=['science','math','reasoning'])
p.add_argument('--topic',required=True); p.add_argument('--start-page',type=int,required=True); p.add_argument('--end-page',type=int,required=True)
a=p.parse_args(); reader=PdfReader(a.pdf); text=''
for n in range(a.start_page,a.end_page+1):
    page=reader.pages[n-1]; mid=float(page.mediabox.width)/2; cols=[[],[]]
    page.extract_text(visitor_text=lambda t,cm,tm,f,s: cols[(tm[4]*cm[0]+cm[4])>=mid].append(t))
    if len(''.join(cols[0]+cols[1]).strip())<100:
        from pdf2image import convert_from_path
        import pytesseract
        im=convert_from_path(a.pdf,dpi=250,first_page=n,last_page=n)[0]; w,h=im.size
        cols=[[pytesseract.image_to_string(im.crop(b),lang='hin+eng',config='--psm 4')] for b in ((0,0,w//2,h),(w//2,0,w,h))]
    text+=''.join(cols[0])+'\n'+''.join(cols[1])+'\n'
rx=re.compile(r'\n\s*\d+\s*\.\s+(.+?)\(a\)(.+?)\(b\)(.+?)\(c\)(.+?)\(d\)(.+?)Ans\s*[.:]+\s*\(([a-d])\)(.*?)(?=\n\s*\d+\s*\.\s|\Z)',re.S)
path=f'data/{a.bank}_bank.json'; bank=json.load(open(path,encoding='utf-8')); seen={x['en']['q'] for x in bank}; added=0
clean=lambda s:' '.join(s.split())
for m in rx.finditer('\n'+text):
    g=m.groups(); q=clean(g[0]); o=[clean(x) for x in g[1:5]]; o[3]=re.split(r'\s*RR[BCP] ',o[3])[0]
    if q in seen or len(set(o))<4: continue
    k='abcd'.index(g[5]); o=[o[k]]+o[:k]+o[k+1:]
    d=dict(q=q,o=o,sol=clean(g[6])[:500])
    bank.append(dict(topic=a.topic,en=d,hi=d)); seen.add(q); added+=1
json.dump(bank,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('added',added,'- check them; imported text is not translated')
