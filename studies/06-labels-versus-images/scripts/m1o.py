"""M1o (Folgetest 24.11.2026, Erkundung): Bildungsregel 'Label = gewöhnliches Wort + o-Präfix'?
Teil A: Präfix o/ot/ok vom ersten Label-Wort abtrennen (sonst unverändert), Kennzahlen wie M1 gegen Modelle 1 Token, 2 Typ, 3 Mischung (lambda angepasst),
        6 ohne q, 7 D leer. Kennzahl o_an hier = Anteil o-Anlaut NACH dem Abtrennen.
Teil B (generativ): Modelle ziehen ein Wort (Token/Typ/Mischung) und setzen mit der echten Häufigkeit ein Präfix davor
        (Verteilung o/ot/ok aus den echten Labels, inkl. 'kein Präfix'); Vergleich mit den UNVERÄNDERTEN echten Labels.
        Variante B2: nur Wörter ziehen, die nicht schon mit o oder q anfangen (Präfix ersetzt den Anlaut nicht, sondern tritt davor).
Ziehpool, Kennzahlen, Lz Hand 4 / Pharma Hand 1, 1000 Läufe wie M1."""
import numpy as np, random
from bcommon import *
import m1
rng=random.Random(SEED+1)
PRE=('ot','ok','o')
def strip(w):
    for p in PRE:
        if w.startswith(p) and len(w)>len(p): return w[len(p):],p
    return w,''
def run(locs,hand):
    R=[e['label'] for e in E if e['loc'] in locs]
    nwd=[len(x.split('.')) for x in R]
    P,tok=m1.pools(hand); tc=Counter(tok); top50=set(w for w,_ in tc.most_common(50))
    other=set(w for e in E if e['loc'].startswith('P') and e['meta'].get('H')!=hand for w in e['words'])
    pre=Counter(strip(x.split('.')[0])[1] for x in R); pk=list(pre); pv=[pre[k] for k in pk]
    Rs=['.'.join([strip(x.split('.')[0])[0]]+x.split('.')[1:]) for x in R]
    out={'praefix_verteilung':dict(pre),'real':m1.metrics(R,top50,other),'real_gestrippt':m1.metrics(Rs,top50,other)}
    def lam_fit(target,make):
        best=None
        for lam in [i/10 for i in range(11)]:
            S=[m1.metrics([make(lam,k) for k in nwd],top50,other) for _ in range(150)]
            z=sum(((target[k]-np.mean([s[k] for s in S]))/(np.std([s[k] for s in S])+1e-9))**2 for k in m1.KEYS)
            if best is None or z<best[0]: best=(z,lam)
        return best[1]
    def summar(S,target):
        d={}
        for k in m1.KEYS:
            a=np.array([s[k] for s in S]); lo,hi=np.percentile(a,[2.5,97.5])
            d[k]=dict(mittel=round(float(a.mean()),2),band=[round(float(lo),2),round(float(hi),2)],im_band=bool(lo<=target[k]<=hi))
        d['treffer']=sum(d[k]['im_band'] for k in m1.KEYS); return d
    def draw(pool,k): return '.'.join(rng.choice(pool) for _ in range(k))
    # Teil A
    A={}
    for m in ('1_token','2_typ','6_ohne_q'): A[m]=summar([m1.metrics([draw(P[m],k) for k in nwd],top50,other) for _ in range(1000)],out['real_gestrippt'])
    mk=lambda lam,k: draw(P['2_typ'] if rng.random()<lam else P['1_token'],k)
    lam=lam_fit(out['real_gestrippt'],mk); A['3_misch']=summar([m1.metrics([mk(lam,k) for k in nwd],top50,other) for _ in range(1000)],out['real_gestrippt']); A['3_misch']['lambda']=lam
    out['A_gestrippt']=A
    # Teil B
    noq=[w for w in P['1_token'] if not w.startswith(('o','q'))]; noqT=sorted(set(noq))
    def withpre(w): p=rng.choices(pk,pv)[0]; return p+w
    B={}
    for name,tokp,typp in (('B1_alle_woerter',P['1_token'],P['2_typ']),('B2_ohne_o_q_anlaut',noq,noqT)):
        for m,pool in (('token',tokp),('typ',typp)):
            B[f'{name}_{m}']=summar([m1.metrics(['.'.join([withpre(rng.choice(pool))]+[rng.choice(pool) for _ in range(k-1)]) for k in nwd],top50,other) for _ in range(1000)],out['real'])
        mkb=lambda lam,k,tp=tokp,yp=typp: '.'.join([withpre(rng.choice(yp if rng.random()<lam else tp))]+[rng.choice(tp) for _ in range(k-1)])
        lam=lam_fit(out['real'],mkb); B[f'{name}_misch']=summar([m1.metrics([mkb(lam,k) for k in nwd],top50,other) for _ in range(1000)],out['real']); B[f'{name}_misch']['lambda']=lam
    out['B_generativ']=B
    out['real']={k:round(float(v),2) for k,v in out['real'].items()}; out['real_gestrippt']={k:round(float(v),2) for k,v in out['real_gestrippt'].items()}
    return out
res={'Lz':run(['Lz'],'4'),'Pharma':run(['Lf','Lc'],'1')}
save('m1o.json',res)
for k,v in res.items():
    print('==',k,'Präfixe',v['praefix_verteilung']); print(' echt',v['real']); print(' gestrippt',v['real_gestrippt'])
    for part in ('A_gestrippt','B_generativ'):
        for m,d in v[part].items(): print(f"  {part[:1]} {m:28} {d['treffer']}/6 "+' '.join(f"{x}:{d[x]['mittel']}{'*' if d[x]['im_band'] else ''}" for x in m1.KEYS)+(f" lam={d['lambda']}" if 'lambda' in d else ''))
