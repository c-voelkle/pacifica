import sys,random,json,os
sys.path.insert(0,'tools'); import chronicler as c
from pathlib import Path
S=Path('outputs/sessions/20261225-chronicler-17-18-21'); v=sys.argv[1]; out=Path('/tmp/blind-'+v); out.mkdir(exist_ok=True)
b=c.Book(); pairs=c.load_pairs(b.ms); T={'the-landlord':'17-the-landlord','the-gazette':'18-the-gazette','the-summer':'21-the-summer'}
new={k:(S/v/(f+'.md')).read_text().strip() for k,f in T.items()}; key={}
def anchors():
    o=[]
    for r in c.BLIND_ANCHORS:
        s,ver=r.split(':'); sc=b.scene(s); o.append((r,sc,pairs[s]['before'] if ver=='before' else sc.prose.strip()))
    return o
for i in (1,2,3):
    it=anchors()+[('NEW '+k,b.scene(k),t) for k,t in new.items()]
    random.Random(f'{v}{i}').shuffle(it)
    (out/f'set-{i}.md').write_text('\n'.join(f"## Passage {n}\n\n[What the reader has just read: {c.words_before(b,s)}]\n\n{t}\n" for n,(r,s,t) in enumerate(it,1)))
    key[f'set-{i}']={n:r for n,(r,s,t) in enumerate(it,1)}
for i in (1,2):
    o=[];k={}
    for n,(s,t) in enumerate(new.items(),1):
        flip=(n+i)%2; cur=b.scene(s).prose.strip(); x,y=(t,cur) if flip else (cur,t)
        o.append(f"## Pair {n}\n\n[What the reader has just read: {c.words_before(b,b.scene(s))}]\n\n### A\n\n{x}\n\n### B\n\n{y}\n"); k[n]=f"{s}: {'A' if flip else 'B'}=new"
    (out/f'pairs-{i}.md').write_text('\n'.join(o)); key[f'pairs-{i}']=k
(S/f'key-{v}.json').write_text(json.dumps(key,indent=1)); print(json.dumps(key))
