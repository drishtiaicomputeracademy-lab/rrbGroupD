import sqlite3
from pathlib import Path
from translate import to_hindi
DB=Path(__file__).parent/'db.sqlite'
def connect():
    db=sqlite3.connect(DB); db.row_factory=sqlite3.Row
    db.execute('create table if not exists q(id integer primary key,subject,chapter,page int,question,a,b,c,d,answer,solution,unique(subject,question))')
    db.execute('create table if not exists done(subject,page int)')
    return db
def get(subject=None,chapter='',keyword='',n=20,hindi=True):
    sql='select * from q where chapter like ? and (question like ? or solution like ?)'; v=[f'%{chapter}%']+[f'%{keyword}%']*2
    if subject: sql+=' and subject=?'; v.append(subject)
    db=connect(); rows=[dict(r) for r in db.execute(sql+' order by random() limit ?',v+[n])]; db.close()
    if hindi:
        for r in rows:
            for k in ('question','a','b','c','d','solution'): r[k]=to_hindi(r[k])
    return rows
