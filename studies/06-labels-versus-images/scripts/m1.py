"""M1 (★): Woher kommt die flache Label-Verteilung? 7 Ziehmodelle × 1000 gegen echte Labels (Lz: Hand 4, Pharma Lf+Lc: Hand 1).
Ziehpool = Nicht-Label-Text derselben Hand (P*, C*, R*). Mehrwort-Labels: Modelle ziehen gleich viele Wörter (Verteilung der Wortzahl wie echt).
Kennzahlen: hapax_pct, top_w, top50 (Anteil Top-50-Wörter des Fließtexts derselben Hand), o_an (Anlaut o), belegt (Form im Text ANDERER Hände belegt), laenge (Glyphen).
Modell 7 = Modell D (kanalsuche/scripts/basis.py) mit leerem Kopierpuffer je Label (erster Schritt eines frischen Generators).
Zeilenanfang: Modell 5a zieht Zeilen-Erstwörter; deren erstes Zeichen ist ein eigenes Randelement (zeilenanfang/ERGEBNIS.md) -> Kennzahl o_an dort mit Vorbehalt."""
import sys,os,numpy as np
from bcommon import *
sys.path.insert(0,os.environ.get('BL_KS','../../03-channel-search-and-generators/scripts'))
import basis
NR=1000; rng=random.Random(SEED)
REG=re.compile(r'[a-z]+')
def nonlabel(hand,loci=('P','C','R')):
    return [e for e in E if e['loc'].startswith(loci) and e['meta'].get('H')==hand]
def wl(es): return [w for e in es for w,u in zip(e['words'],e['unsure']) if not u]
def pools(hand):
    es=nonlabel(hand); tok=wl(es); P={}
    P['1_token']=tok
    P['2_typ']=sorted(set(tok))
    P['6_ohne_q']=[w for w in tok if not w.startswith('q')]
    # Absatz-Erstwörter: erstes reguläres Wort eines Eintrags mit <%> oder '@'-Locus P*
    pf=[];lf=[];ll=[]
    for e in es:
        ws=[w for w,u in zip(e['words'],e['unsure']) if not u]
        if not ws: continue
        if e['loc'].startswith('P') and (e['par'] or e['sep']=='@'): pf.append(ws[0])
        elif e['loc'].startswith('P'): lf.append(ws[0])
        if e['loc'].startswith('P'): ll.append(ws[-1])
    P['4_absatz_erst']=pf; P['5a_zeile_erst']=lf; P['5b_zeile_letzt']=ll
    return P,tok
def metrics(L,top50,other):
    c=Counter(L); f=sorted(c.values(),reverse=True)+[0,0,0]
    ws=[x.split('.')[0] for x in L]
    return dict(hapax_pct=100*sum(v==1 for v in c.values())/len(L),top_w=(3*f[0]+2*f[1]+f[2])/6,
                top50=100*np.mean([w in top50 for w in ws]),o_an=100*np.mean([w.startswith('o') for w in ws]),
                belegt=100*np.mean([x in other for x in L]),laenge=np.mean([len(glyphs(x.replace('.',''))) for x in L]))
KEYS=['hapax_pct','top_w','top50','o_an','belegt','laenge']
def run(name,locs,hand):
    real=[e for e in E if e['loc'] in locs]
    R=[e['label'] for e in real]
    nwd=[len(x.split('.')) for x in R]
    P,tok=pools(hand); tc=Counter(tok); top50=set(w for w,_ in tc.most_common(50))
    other=set(w for e in E if e['loc'].startswith('P') and e['meta'].get('H')!=hand for w in e['words'])
    real_m=metrics(R,top50,other)
    def draw(pool,k): return '.'.join(rng.choice(pool) for _ in range(k))
    sims={}
    for m,pool in P.items():
        sims[m]=[metrics([draw(pool,k) for k in nwd],top50,other) for _ in range(NR)]
    # 3: Mischung lambda (Gitter 0..1, Schritt 0.1), Anpassung = min Summe z^2 über Kennzahlen (je 200 Läufe), dann 1000
    best=None
    for lam in [i/10 for i in range(11)]:
        S=[metrics([draw(P['2_typ'] if rng.random()<lam else P['1_token'],k) for k in nwd],top50,other) for _ in range(200)]
        z=sum(((real_m[k]-np.mean([s[k] for s in S]))/(np.std([s[k] for s in S])+1e-9))**2 for k in KEYS)
        if best is None or z<best[0]: best=(z,lam)
    lam=best[1]
    sims['3_misch']=[metrics([draw(P['2_typ'] if rng.random()<lam else P['1_token'],k) for k in nwd],top50,other) for _ in range(NR)]
    # 7: Modell D, leerer Puffer je Label
    seed=[SEED]
    def dlabel(k):
        seed[0]+=1; g=basis.GenD(seed[0]); return '.'.join(g.step() for _ in range(k))  # k>1: Folgewörter dürfen aus dem eigenen Label kopieren
    sims['7_D_leer']=[metrics([dlabel(k) for k in nwd],top50,other) for _ in range(NR)]
    out={'real':real_m,'lambda':lam,'pool_n':{m:len(p) for m,p in P.items()},'modelle':{}}
    for m,S in sims.items():
        d={}
        for k in KEYS:
            a=np.array([s[k] for s in S]); lo,hi=np.percentile(a,[2.5,97.5])
            p2=2*min(np.mean(a<=real_m[k]),np.mean(a>=real_m[k]))
            d[k]=dict(mittel=round(float(a.mean()),2),band=[round(float(lo),2),round(float(hi),2)],im_band=bool(lo<=real_m[k]<=hi),p2=round(float(min(1,p2)),4))
        d['treffer']=sum(d[k]['im_band'] for k in KEYS); d['trifft']=d['treffer']==6
        out['modelle'][m]=d
    pos=['4_absatz_erst','5a_zeile_erst','5b_zeile_letzt','6_ohne_q']
    bestpos=max(pos,key=lambda m:(out['modelle'][m]['treffer'],-abs(out['modelle'][m]['hapax_pct']['mittel']-real_m['hapax_pct'])))
    out['bestaetigend']=dict(modell=bestpos,hapax_real=round(real_m['hapax_pct'],2),hapax_modell=out['modelle'][bestpos]['hapax_pct'],p2=out['modelle'][bestpos]['hapax_pct']['p2'])
    return out
if __name__=="__main__":
  res={"Lz":run('Lz',['Lz'],'4'),'Pharma':run('Pharma',['Lf','Lc'],'1')}
  save('m1.json',res)
  for k,v in res.items():
      print('==',k,{a:round(b,2) for a,b in v['real'].items()},'lambda',v['lambda'],v['pool_n'])
      for m,d in v['modelle'].items(): print(f"  {m:15} treffer {d['treffer']}/6  "+'  '.join(f"{x}:{d[x]['mittel']}{'*' if d[x]['im_band'] else ''}" for x in KEYS))
      print('  bestätigend:',v['bestaetigend'])
