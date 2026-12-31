"""PDF -> db.sqlite (OCR). रुकने पर दोबारा चलाएँ, वहीं से शुरू होगा।
python extract.py pdfs/science.pdf science [start end]"""
import sys, re, sqlite3, subprocess
from pdf2image import convert_from_path
import pytesseract
from pypdf import PdfReader
from bank import DB, connect
def ocr(pdf,n):
    im=convert_from_path(pdf,dpi=200,first_page=n,last_page=n)[0]; w,h=im.size
    return '\n'.join(pytesseract.image_to_string(im.crop(b),lang='hin+eng',config='--psm 4') for b in ((0,0,w//2,h),(w//2,0,w,h)))
RX=re.compile(r'\n\s*\d+\s*\.\s+(.+?)\(a\)(.+?)\(b\)(.+?)\(c\)(.+?)\(d\)(.+?)Ans\s*[.:]+\s*\(([a-d])\)(.*?)(?=\n\s*\d+\s*\.\s|\Z)',re.S)
def clean(s): return ' '.join(s.split())
def main():
    pdf,sub=sys.argv[1],sys.argv[2]; db=connect()
    total=len(PdfReader(pdf).pages)
    start,end=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (1,total)
    for n in range(start,end+1):
        if db.execute('select 1 from done where subject=? and page=?',(sub,n)).fetchone(): continue
        head=ocr(pdf,n); found=0
        for m in RX.finditer('\n'+head):
            g=[clean(x) for x in m.groups()]
            opts=g[1:4]+[re.split(r'\s*RR[BCP] ',g[4])[0]]
            chapter=(head.strip().splitlines() or [''])[-1].replace('YCT','').strip(' 0123456789')
            db.execute('insert or ignore into q(subject,chapter,page,question,a,b,c,d,answer,solution) values(?,?,?,?,?,?,?,?,?,?)',
                       (sub,chapter,n,g[0],*opts,g[5],g[6][:600])); found+=1
        db.execute('insert into done values(?,?)',(sub,n)); db.commit()
        print(f'{sub} page {n}/{end}: {found}',flush=True)
if __name__=='__main__': main()
