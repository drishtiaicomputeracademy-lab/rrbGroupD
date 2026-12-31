import random
from flask import Flask, render_template, request, jsonify
from question_engine import build
from ca_scraper import headlines
app=Flask(__name__)
@app.get('/')
def index(): return render_template('index.html',news=headlines())
@app.get('/exam')
def exam(): return render_template('exam.html')
@app.get('/scorecard')
def scorecard(): return render_template('scorecard.html')
@app.get('/api/test')
def test():
    seed=random.randrange(10**9); topics=request.args.getlist('t')
    qs=build(seed,topics)
    return jsonify(seed=seed,topics=topics,questions=[dict(section=q['section'],topic=q['topic'],**{L:dict(q=q[L]['q'],options=q[L]['options']) for L in ('en','hi')}) for q in qs])
@app.post('/api/submit')
def submit():
    d=request.get_json()
    return jsonify(build(int(d['seed']),d.get('topics')))
if __name__=='__main__': app.run(debug=False)
