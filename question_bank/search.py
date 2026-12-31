"""python search.py ओम"""
import sys
from bank import get
for r in get(keyword=' '.join(sys.argv[1:]),n=10):
    print(f"\n[{r['subject']} | page {r['page']}] {r['question']}\n a) {r['a']}  b) {r['b']}  c) {r['c']}  d) {r['d']}\n उत्तर: {r['answer']}")
