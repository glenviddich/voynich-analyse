"""M0: Replikation Zandbergen (labels.html, 11.09.2026) + Bestandszahlen je Label-Typ.
Definition wie dort: Label = ganzer Eintrag (Mehrwort mit '.'), Kommas = kein Leerzeichen; Hapax-% = Hapax-Typen / Token;
gewichtetes Top-Wort = (3*f1+2*f2+1*f3)/6. Abbruch bei >3 Pp oder >±2 gemeinsamen Typen Abweichung."""
from bcommon import *
def zl(e): return re.sub(r'\.+','.',e['label'])
def stats(L):
    c=Counter(L); f=sorted(c.values(),reverse=True)+[0,0,0]
    return dict(n=len(L),types=len(c),hapax=sum(1 for v in c.values() if v==1),hapax_pct=round(100*sum(1 for v in c.values() if v==1)/len(L),1),
                top=f[0],top_w=round((3*f[0]+2*f[1]+f[2])/6,2),okot=round(100*sum(1 for x in L if x.startswith(('ok','ot')))/len(L),1))
# Kommas entfernen: bparse ersetzt ',' durch '.', daher für Zandbergen-Lesart neu aus Rohzeile
import bparse
raw={}
for line in open(bparse.ZL,encoding='utf-8',errors='replace'):
    m=re.match(r'^<'+bparse.PG+r'\.(\d+),[@&+=~*/-](\w+)>\s*(.*)$',line.rstrip())
    if m:
        t=re.sub(r'<!.*?>','',m.group(4)); t=re.sub(r'<->|<~>','.',t); t=re.sub(r'<[^>]*>','',t); t=t.replace(',','')
        raw[(m.group(1),int(m.group(2)))]='.'.join(bparse.clean(w) for w in t.split('.') if bparse.clean(w))
def lab(locs): return [raw[(e['page'],e['n'])] for e in E if e['loc'] in locs]
Z=lab(['Lz']); PH=lab(['Lf','Lc'])
res={'Lz':stats(Z),'Pharma':stats(PH)}
shared=set(Z)&set(PH); res['shared_types']=len(shared); res['shared_list']=sorted(shared)
ref={'Lz':dict(hapax_pct=80,top=5,top_w=4.8,okot=52),'Pharma':dict(hapax_pct=89,top=3,top_w=2.8,okot=32),'shared':13}
res['ref_zandbergen']=ref
abw=[abs(res['Lz']['hapax_pct']-80),abs(res['Pharma']['hapax_pct']-89)]
res['abbruch']=bool(max(abw)>3 or abs(len(shared)-13)>2)
# Zusatz je Label-Typ: Anteil im Fließtext belegt, mittlerer Rang, Anteil Top-50
run=toks_of(running()); rc=Counter(run); rank={w:i+1 for i,(w,_) in enumerate(rc.most_common())}; top50=set(w for w,_ in rc.most_common(50))
extra={}
for t in LTYPES+['fRos']:
    L=[e for e in E if (e['loc']==t if t!='fRos' else e['page']=='fRos' and e['loc']=='L0')]
    if t=='L0': L=[e for e in L if e['page']!='fRos']
    ws=[raw[(e['page'],e['n'])] for e in L]; single=[w for w in ws if '.' not in w and re.fullmatch(r'[a-z]+',w)]
    inrun=[w for w in single if w in rc]
    extra[t]=dict(n=len(ws),einwort_regulaer=len(single),im_fliesstext_pct=round(100*len(inrun)/max(1,len(single)),1),
                  rang_median=sorted(rank[w] for w in inrun)[len(inrun)//2] if inrun else None,
                  top50_pct=round(100*sum(w in top50 for w in single)/max(1,len(single)),1),**{k:v for k,v in stats(ws).items() if k in('hapax_pct','top_w','okot')})
res['je_typ']=extra
save('m0.json',res); print(json.dumps(res,ensure_ascii=False,indent=1))
