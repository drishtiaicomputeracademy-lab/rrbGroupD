import json, random, math
from fractions import Fraction
from pathlib import Path
D=Path(__file__).parent/'data'
PLAN={'science':25,'math':25,'reasoning':30,'ga':20}
# topic|English|Hindi|answer expression  (a,b: 2-12, c: 2-6, n: multiple of 100, p: percent)
SCI="""Work and Energy|KE (J) of {a} kg at {b} m/s|{a} kg, {b} m/s: गतिज ऊर्जा (J)|a*b*b/2
Work and Energy|PE (J) of {a} kg at height {b} m, g=10|{a} kg, ऊँचाई {b} m, g=10: स्थितिज ऊर्जा (J)|10*a*b
Work and Energy|Work (J): {a} N force moves a body {b} m along it|{a} N बल से {b} m विस्थापन में कार्य (J)|a*b
Work and Energy|Power (W) when {a*b*c} J is done in {c} s|{c} s में {a*b*c} J कार्य: शक्ति (W)|a*b
Work and Energy|Energy (kWh) used by a {a*100} W device in {b} h|{a*100} W उपकरण {b} घंटे: ऊर्जा (kWh)|a*b/10
Laws of Motion|Force (N) for mass {a} kg, acceleration {b} m/s²|{a} kg, त्वरण {b} m/s²: बल (N)|a*b
Laws of Motion|Momentum (kg m/s) of {a} kg at {b} m/s|{a} kg, {b} m/s: संवेग (kg m/s)|a*b
Laws of Motion|Acceleration (m/s²) of {c} kg under {a*c} N|{c} kg पर {a*c} N: त्वरण (m/s²)|a
Motion|Speed (m/s) from rest, a={a} m/s², t={b} s|विराम से, a={a} m/s², t={b} s: वेग (m/s)|a*b
Motion|Distance (m) from rest, a={a} m/s², t={b} s|विराम से, a={a} m/s², t={b} s: दूरी (m)|a*b*b/2
Gravitation|Weight (N) of {a} kg, g=9.8|{a} kg का भार (N), g=9.8|a*9.8
Electricity|Voltage (V): {a} A through {b} Ω|{b} Ω में {a} A: विभवांतर (V)|a*b
Electricity|Power (W): {a} A through {b} Ω|{b} Ω में {a} A: शक्ति (W)|a*a*b
Electricity|Series resistance (Ω) of {a} Ω and {b} Ω|{a} Ω, {b} Ω श्रेणीक्रम: प्रतिरोध (Ω)|a+b
Electricity|Parallel resistance (Ω) of {a*c*(c+1)} Ω and {a*(c+1)} Ω|{a*c*(c+1)} Ω, {a*(c+1)} Ω समान्तर क्रम: प्रतिरोध (Ω)|a*c
Electricity|Charge (C): {a} A for {b} s|{a} A धारा {b} s तक: आवेश (C)|a*b
Light|Power (D) of a convex lens, f={a*10} cm|उत्तल लेंस, f={a*10} cm: क्षमता (D)|10/a
Light|Focal length (cm) of a mirror with radius {2*a} cm|वक्रता त्रिज्या {2*a} cm: फोकस दूरी (cm)|a
Sound|Wave speed (m/s): {a*50} Hz, wavelength {b} m|{a*50} Hz, तरंगदैर्ध्य {b} m: चाल (m/s)|50*a*b
Atoms|Mass (g) of {a} mol water (18 g/mol)|{a} मोल जल का द्रव्यमान (g)|18*a"""
MATH="""Percentage|{p}% of {n}|{n} का {p}%|n*p/100
Percentage|{n} raised by {p}% becomes|{n} में {p}% वृद्धि पर मान|n*(100+p)/100
Profit and Loss|CP ₹{n}, profit {p}%: SP|क्रय मूल्य ₹{n}, लाभ {p}%: विक्रय मूल्य|n*(100+p)/100
Profit and Loss|CP ₹{n}, loss {p}%: SP|क्रय मूल्य ₹{n}, हानि {p}%: विक्रय मूल्य|n*(100-p)/100
Discount|Marked ₹{n}, discount {p}%: SP|अंकित मूल्य ₹{n}, छूट {p}%: विक्रय मूल्य|n*(100-p)/100
Simple Interest|SI on ₹{n} at {a}% for {c} years|₹{n}, {a}%, {c} वर्ष: साधारण ब्याज|n*a*c/100
Compound Interest|CI on ₹{n} at 10% for 2 years|₹{n}, 10%, 2 वर्ष: चक्रवृद्धि ब्याज|n*21/100
Ratio|Divide ₹{(a+b)*c} in {a}:{b}; first share|₹{(a+b)*c} को {a}:{b} में बाँटें; पहला भाग|a*c
Ratio|If {a}:{b} = {a*c}:x, find x|{a}:{b} = {a*c}:x हो तो x|b*c
Time and Work|A takes {3*c} days, B {6*c}; days together|A {3*c}, B {6*c} दिन; साथ में दिन|2*c
Time and Work|{a} men take {b*c} days; days for {a*c} men|{a} आदमी {b*c} दिन; {a*c} आदमी के दिन|b
Pipe and Cistern|Pipe fills in {3*c} h, leak empties in {6*c} h; fill time (h)|नल {3*c} घंटे में भरे, रिसाव {6*c} में खाली करे; भरने का समय|6*c
Speed Time Distance|Distance (km) at {a*10} km/h in {c} h|{a*10} km/h से {c} घंटे में दूरी (km)|10*a*c
Speed Time Distance|Convert {18*a} km/h to m/s|{18*a} km/h को m/s में बदलें|5*a
Trains|Time (s): {50*a} m train passes a pole at {5*c} m/s|{50*a} m ट्रेन {5*c} m/s से खंभा पार करे: समय (s)|10*a/c
Trains|Time (s): {10*a*c} m train crosses {10*b*c} m bridge at {10*c} m/s|{10*a*c} m ट्रेन {10*b*c} m पुल, {10*c} m/s: समय (s)|a+b
Number System|Remainder when {a*b*c+1} is divided by {b}|{a*b*c+1} को {b} से भाग देने पर शेष|(a*b*c+1)%b
Number System|Unit digit of {a}^{b}|{a}^{b} का इकाई अंक|pow(a,b,10)
Number System|Missing digit d so that {c}d is divisible by 9|{c}d, 9 से विभाज्य हो तो d|9-c
Simplification|{b} + {a} × {c} − {a}|{b} + {a} × {c} − {a}|b+a*c-a
Simplification|({a} + {b}) × {c}|({a} + {b}) × {c}|(a+b)*c
LCM and HCF|LCM of {a*c} and {b*c}|{a*c} और {b*c} का ल.स.|math.lcm(a*c,b*c)
LCM and HCF|HCF of {c*b} and {c*(b+1)}|{c*b} और {c*(b+1)} का म.स.|c
Mensuration 2D|Rectangle area, sides {a}, {b}|आयत {a}×{b} का क्षेत्रफल|a*b
Mensuration 2D|Perimeter of rectangle {a}, {b}|आयत {a}, {b} का परिमाप|2*(a+b)
Mensuration 2D|Triangle area, base {2*a}, height {b}|त्रिभुज आधार {2*a}, ऊँचाई {b}: क्षेत्रफल|a*b
Mensuration 2D|Circle area, radius {7*c} (π=22/7)|त्रिज्या {7*c} के वृत्त का क्षेत्रफल (π=22/7)|154*c*c
Mensuration 3D|Volume of cube, side {a}|भुजा {a} के घन का आयतन|a**3
Mensuration 3D|Surface area of cube, side {a}|भुजा {a} के घन का पृष्ठ क्षेत्रफल|6*a*a
Mensuration 3D|Cuboid volume {a}×{b}×{c}|घनाभ {a}×{b}×{c} का आयतन|a*b*c
Mensuration 3D|Cylinder curved area, r=7, h={a} (π=22/7)|बेलन r=7, h={a}: वक्र पृष्ठ (π=22/7)|44*a
Trigonometry|{2*a} × sin 30° + {b}|{2*a} × sin 30° + {b}|a+b
Trigonometry|{a} × tan 45° + {2*b} × cos 60°|{a} × tan 45° + {2*b} × cos 60°|a+b
Statistics|Mean of {a}, {a+b}, {a+2*b}|{a}, {a+b}, {a+2*b} का माध्य|a+b
Statistics|Median of {a+4}, {a}, {a+9}, {a+1}, {a+6}|{a+4}, {a}, {a+9}, {a+1}, {a+6} की माध्यिका|a+4
Statistics|Mode of {a}, {b+a}, {a}, {a+1}, {a}|{a}, {b+a}, {a}, {a+1}, {a} का बहुलक|a
Data Interpretation|Sales {n}, {n+b}, {n+2*b}: total|बिक्री {n}, {n+b}, {n+2*b}: कुल|3*n+3*b"""
# topic|English|Hindi|answer|three wrong (all expressions in braces)|rule
REA="""Number Series|{a}, {a+b}, {a+2*b}, ?|{a}, {a+b}, {a+2*b}, ?|a+3*b
Number Series|{a}, {2*a}, {4*a}, ?|{a}, {2*a}, {4*a}, ?|8*a
Number Series|{a*a}, {(a+1)**2}, {(a+2)**2}, ?|{a*a}, {(a+1)**2}, {(a+2)**2}, ?|(a+3)**2
Number Series|{b**3}, {(b+1)**3}, ?|{b**3}, {(b+1)**3}, ?|(b+2)**3
Number Series|{a}, {a+1}, {a+3}, {a+6}, ?|{a}, {a+1}, {a+3}, {a+6}, ?|a+10
Analogy|{a} : {a*a+1} :: {b} : ?|{a} : {a*a+1} :: {b} : ?|b*b+1
Analogy|{a} : {a**3} :: {c} : ?|{a} : {a**3} :: {c} : ?|c**3
Mathematical Operations|If + means ×, then {a} + {b} = ?|यदि + का अर्थ × है, तो {a} + {b} = ?|a*b
Mathematical Operations|If × means −, then {a+b} × {b} = ?|यदि × का अर्थ − है, तो {a+b} × {b} = ?|a
Ranking|{a}th from left and {b}th from right. Row size?|बाएँ से {a}वाँ, दाएँ से {b}वाँ। पंक्ति में कुल?|a+b-1
Direction|Walk {3*a} m north, then {4*a} m east. Distance from start (m)?|{3*a} m उत्तर, फिर {4*a} m पूर्व। आरंभ से दूरी (m)?|5*a
Direction|Walk {a+b} m east, then {b} m west. Distance from start (m)?|{a+b} m पूर्व, फिर {b} m पश्चिम। दूरी (m)?|a
Coding-Decoding|If A=1, B=2, value of {L} is|यदि A=1, B=2, तो {L} का मान|ord(L)-64
Alphabet Series|Letter {a} places after {L}|{L} के {a} स्थान बाद का अक्षर|chr((ord(L)-65+a)%26+65)
Alphabet Series|Opposite letter of {L}|{L} का विपरीत अक्षर|chr(155-ord(L))"""
# topic|question en|hi|correct~wrong~wrong~wrong en|hi|rule
VERBAL="""Syllogism|All pens are books. All books are cups. Conclusion?|सभी पेन किताब हैं। सभी किताब कप हैं। निष्कर्ष?|All pens are cups~All cups are pens~No pen is a cup~No book is a cup|सभी पेन कप हैं~सभी कप पेन हैं~कोई पेन कप नहीं~कोई किताब कप नहीं|A⊂B⊂C
Syllogism|Some cats are dogs. All dogs are rats. Conclusion?|कुछ बिल्ली कुत्ते हैं। सभी कुत्ते चूहे हैं। निष्कर्ष?|Some cats are rats~All cats are rats~No cat is a rat~All rats are cats|कुछ बिल्ली चूहे हैं~सभी बिल्ली चूहे हैं~कोई बिल्ली चूहा नहीं~सभी चूहे बिल्ली हैं|some + all
Syllogism|No car is a bus. All buses are vans. Conclusion?|कोई कार बस नहीं। सभी बस वैन हैं। निष्कर्ष?|Some vans are not cars~No van is a car~All vans are cars~All cars are vans|कुछ वैन कार नहीं~कोई वैन कार नहीं~सभी वैन कार हैं~सभी कार वैन हैं|buses are vans but not cars
Classification|Odd one out|भिन्न चुनें|Carrot~Mango~Apple~Banana|गाजर~आम~सेब~केला|Others are fruits
Classification|Odd one out|भिन्न चुनें|Copper~Oxygen~Nitrogen~Hydrogen|ताँबा~ऑक्सीजन~नाइट्रोजन~हाइड्रोजन|Others are gases
Analogy|Doctor : Hospital :: Teacher : ?|डॉक्टर : अस्पताल :: शिक्षक : ?|School~Court~Farm~Bank|विद्यालय~न्यायालय~खेत~बैंक|workplace
Blood Relations|A man is the son of my father's only son. I am male. He is my?|वह मेरे पिता के इकलौते पुत्र का पुत्र है। मैं पुरुष हूँ। वह मेरा?|Son~Brother~Nephew~Father|पुत्र~भाई~भतीजा~पिता|only son = me
Blood Relations|My mother's brother is my|मेरी माँ का भाई मेरा|Maternal uncle~Paternal uncle~Grandfather~Cousin|मामा~चाचा~दादा~चचेरा भाई|mother's side
Venn Diagrams|Relation: Mothers, Women, Doctors|माँ, महिला, डॉक्टर का संबंध|Mothers inside Women, Doctors overlaps~Three separate circles~All identical~Doctors inside Mothers|माँ महिलाओं में, डॉक्टर अतिव्यापी~तीन अलग वृत्त~तीनों समान~डॉक्टर माँ के अंदर|every mother is a woman
Statement and Assumption|Notice: 'Keep the station clean.' Assumption?|सूचना: 'स्टेशन साफ रखें।' पूर्वधारणा?|People may follow it~Nobody reads notices~Station is always clean~Cleaning is banned|लोग पालन कर सकते हैं~कोई सूचना नहीं पढ़ता~स्टेशन सदा साफ है~सफाई प्रतिबंधित है|a notice assumes readers may act
Statement and Conclusion|Ravi passed because he studied. Conclusion?|रवि पढ़ने से पास हुआ। निष्कर्ष?|Study helped Ravi~Nobody else passed~Ravi never studies~Exams are easy|पढ़ाई ने रवि की मदद की~और कोई पास नहीं हुआ~रवि कभी नहीं पढ़ता~परीक्षा आसान है|only this is supported"""
COUNT={k:len(v.split('\n')) for k,v in dict(science=SCI,math=MATH,reasoning=REA,verbal=VERBAL).items()}
def fill(t,v):
    import re
    return re.sub(r'\{([^}]*)\}',lambda m:str(eval(m[1],{},v)),t)
def formula(line,r):
    topic,en,hi,ex=line.split('|')
    v=dict(a=r.randint(2,12),b=r.randint(2,12),c=r.randint(2,6),n=100*r.randint(2,40),p=r.choice([10,20,25,40,50]),L=r.choice('BCDEFGHJKMNPQRSTW'),math=math)
    ans=eval(ex,v.copy()); en,hi,sub=fill(en,v),fill(hi,v),ex
    for k in 'abcnp': sub=__import__('re').sub(rf'\b{k}\b',str(v[k]),sub)
    if isinstance(ans,str):
        o=[ans]+r.sample([x for x in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' if x!=ans],3)
    else:
        f=Fraction(ans).limit_denominator(100); ans=int(f) if f.denominator==1 else round(float(f),2)
        step=max(1,round(abs(ans)/10)) if isinstance(ans,int) else max(.1,round(ans/10,1))
        o=[ans]+[round(ans+j*step,2) if isinstance(ans,float) else ans+j*step for j in r.sample([1,2,3,4,-1] ,3)]
        if ans>=0: o=[ans]+[abs(x) if x>=0 else ans+9+i for i,x in enumerate(o[1:])]
    o=list(map(str,o)); calc=sub.replace('**','^').replace('*','×')
    return dict(topic=topic,en=dict(q=en,o=o,sol=f'Calculation: {calc} = {o[0]}'),hi=dict(q=hi,o=o,sol=f'गणना: {calc} = {o[0]}'))
def verbal(line):
    t,q,h,o,ho,rule=line.split('|'); o=o.split('~'); ho=ho.split('~')
    return dict(topic=t,en=dict(q=q,o=o,sol=f'Rule: {rule}. Answer: {o[0]}'),hi=dict(q=h,o=ho,sol=f'नियम: {rule}. उत्तर: {ho[0]}'))
def build(seed,topics=None):
    r=random.Random(seed); load=lambda f:json.loads((D/f).read_text(encoding='utf-8'))
    gk=load('gk_ca_bank.json'); out=[]
    for sec,n in PLAN.items():
        if sec=='ga':
            items=r.sample(gk['ca'],16)+r.sample(gk['static'],4)
        else:
            gens=[lambda l=l:formula(l,r) for l in dict(science=SCI,math=MATH,reasoning=REA)[sec].split('\n')]
            if sec=='reasoning': gens+=[lambda l=l:verbal(l) for l in VERBAL.split('\n')]
            gens+=[lambda x=x:x for x in load(f'{sec}_bank.json')]
            items=[]; seen=set(); pool=[]; tries=0
            while len(items)<n and tries<2000:
                tries+=1
                if not pool: pool=gens[:]; r.shuffle(pool)
                it=pool.pop()(); key=it['en']['q']+it['en']['o'][0]
                if key not in seen and len(set(it['en']['o']))==4: seen.add(key); items.append(it)
        r.shuffle(items)
        for it in items:
            order=r.sample(range(4),4)
            q=dict(section=sec,topic=it['topic'],answer=order.index(0))
            for L in ('en','hi'): q[L]=dict(q=it[L]['q'],options=[it[L]['o'][i] for i in order],sol=it[L]['sol'])
            out.append(q)
    return [x for x in out if x['topic'] in topics] if topics else out
