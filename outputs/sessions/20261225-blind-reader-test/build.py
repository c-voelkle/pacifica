import re,subprocess,random,os,json
D='manuscript/1-founding/1.1-road-west/'; T=os.path.dirname(os.path.abspath(__file__))
P=[('1.1.2-monterey-split-keys/11-santa-barbara.md','pentecost'),('1.1.2-monterey-split-keys/12-the-gate.md','different-doors'),('1.1.2-monterey-split-keys/12-the-gate.md','five-months'),('1.1.3-six-month-silence/13-the-bar.md','the-bridge'),('1.1.3-six-month-silence/14-queretaro.md','london-and-washington'),('1.1.3-six-month-silence/16-sutters-fort.md','the-opening-managed'),('1.1.3-six-month-silence/18-the-window.md','the-gazette'),('1.1.4-flood-oath-register/21-sonora.md','the-summer')]
C=[('1.1.1-flooded-river/03','three-fires'),('1.1.3-six-month-silence/17','the-landlord'),('1.1.4-flood-oath-register/24','who-rode-ahead')]
def scenes(t):
    t=re.sub(r'^\+\+\+.*?\+\+\+\n','',t,flags=re.S); o=[]
    for b in re.split(r'(?m)^(?=§ )',t)[1:]:
        h,b2=b.split('\n',1); o.append((h.split()[1],re.sub(r'<!--.*?-->','',b2,flags=re.S).strip()))
    return o
def show(f,rev): return subprocess.run(['git','show',f'{rev}:{D}{f}'],capture_output=True,text=True,check=True).stdout
def get(f,s,rev):
    sc=scenes(show(f,rev)); i=[x[0] for x in sc].index(s)
    prev=' '.join(sc[i-1][1].split('\n\n')[-2:]) if i else ''
    w=prev.split(); prev=('… ' if len(w)>110 else '')+' '.join(w[-110:])
    return prev,sc[i][1]
OLD,NEW='39c2225~1','204835c'
for i,(p,s) in enumerate(C):
    import glob; C[i]=(glob.glob(D+p+'-*.md')[0][len(D):],s)
txt={}
for f,s in P:
    prev,o=get(f,s,OLD); _,n=get(f,s,NEW); txt[s]={'prev':prev,'old':o,'new':n}
for f,s in C:
    prev,n=get(f,s,NEW); txt[s]={'prev':prev,'kept':n}
X={'pentecost','five-months','london-and-washington','the-gazette'}
key={}
def setpk(name,newset,seed):
    items=[(s,'new' if s in newset else 'old') for _,s in P]+[(s,'kept') for _,s in C]
    random.Random(seed).shuffle(items); out=[]
    for n,(s,v) in enumerate(items,1):
        out.append(f"## Passage {n}\n\n[What the reader has just read: {txt[s]['prev'] or 'nothing; the chapter opens here.'}]\n\n{txt[s][v]}\n")
    key[name]={n:f'{s}:{v}' for n,(s,v) in enumerate(items,1)}
    open(f'{T}/packets/{name}.md','w').write('\n'.join(out))
allp={s for _,s in P}
setpk('set-1',X,11); setpk('set-2',allp-X,22); setpk('set-3',X,33); setpk('set-4',allp-X,44)
def pair(name,seed,flip):
    r=random.Random(seed); sides=[r.random()<.5 for _ in P]; out=[]; k={}
    for n,((_,s),side) in enumerate(zip(P,sides),1):
        a,b=('old','new') if side^flip else ('new','old')
        k[n]=f'{s}: A={a} B={b}'
        out.append(f"## Pair {n}\n\n[What the reader has just read: {txt[s]['prev'] or 'nothing; the chapter opens here.'}]\n\n### A\n\n{txt[s][a]}\n\n### B\n\n{txt[s][b]}\n")
    key[name]=k; open(f'{T}/packets/{name}.md','w').write('\n'.join(out))
pair('pairs-1',5,False); pair('pairs-2',5,True)
json.dump(key,open(f'{T}/key.json','w'),indent=1)
