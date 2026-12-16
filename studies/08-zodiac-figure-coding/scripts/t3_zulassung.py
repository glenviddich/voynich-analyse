"""A4/A5 des Plans tierkreis-kodierung/PLAN.md: κ zwischen K1 und K2, Konsens, menschliche Gegenprobe, Streuung, Zulassung.
Aufruf: python3 t3_zulassung.py K1.csv K2.csv [denis.csv] [--pilot]
  --pilot: nur κ(K1,K2) je Merkmal ausgeben (für die einmalige Schärfung), nichts schreiben außer daten/pilot_kappa.json.
Sonst Ausgabe: daten/konsens.csv, daten/zulassung.json.

Festlegungen (vor Sicht der Hauptdaten, 24.11.2026):
- Konsens: Wert nur, wenn K1 == K2 und nicht '?'; sonst '?'.
- Mensch = Stolfi, wo vorhanden. „Vorhanden" heißt: Stolfi liefert für das Merkmal BEIDE Werte (bzw. mind. zwei Werte)
  auf je mindestens 5 Figuren. Für `kopf` nennt Stolfi nur Kopfschmuck, wenn er da ist (kein „bloß“) → kein Gegenstück, Mensch = Denis.
- halteschnur / freier_schweif: Stolfi prüft das ODER (sein „t“), Denis die Trennung. Ein Merkmal braucht beide Prüfungen ≥ 0,60;
  fehlt Denis noch, läuft es mit bestandenem Stolfi-ODER als vorläufig.
- Streuung: je Schicht Seite × Ring (mind. 4 bekannte Konsenswerte) Anteil aller Werte außer dem häufigsten; Seite zählt, wenn eine ihrer
  Schichten ≥ 15 % erreicht. Nötig: ≥ 6 Seiten.
- κ(Konsens, Mensch) braucht mind. 15 gemeinsame Figuren, sonst gilt die Prüfung als nicht vorhanden (vorläufig)."""
import os,sys,csv,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import tkcore as T
from collections import Counter,defaultdict
args=[a for a in sys.argv[1:] if not a.startswith('--')]; PILOT='--pilot' in sys.argv
K1=T.load_coding(args[0]); K2=T.load_coding(args[1]); D=T.load_coding(args[2]) if len(args)>2 else {}
R=T.rows(); byid={f"{r['page']}.{r['n']}":r for r in R}
ids=[i for i in byid if i in K1 and i in K2]
M=lambda v: v in T.MISS
out=dict(n_figuren=len(ids),merkmale={})
for f in T.FE:
    k,n=T.kappa([K1[i][f] for i in ids],[K2[i][f] for i in ids])
    out['merkmale'][f]=dict(kappa_k1k2=k,n_beide=n,verteilung_k1=dict(Counter(K1[i][f] for i in ids)),verteilung_k2=dict(Counter(K2[i][f] for i in ids)))
if PILOT:
    json.dump(out,open(os.path.join(T.BASE,'data','pilot_kappa.json'),'w'),ensure_ascii=False,indent=1)
    for f,d in out['merkmale'].items(): print(f'{f:15s} κ={d["kappa_k1k2"]} n={d["n_beide"]}')
    sys.exit()
C={i:{f:(K1[i][f] if K1[i][f]==K2[i][f] and not M(K1[i][f]) else '?') for f in T.FE} for i in ids}
with open(os.path.join(T.BASE,'data','konsens.csv'),'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['id']+T.FE+['notiz'])
    for i in sorted(C): w.writerow([i]+[C[i][f] for f in T.FE]+[''])
G={i:T.stolfi_gold(byid[i]) for i in ids}
def stolfi_ok(key):
    c=Counter(G[i][key] for i in ids if key in G[i] and not M(G[i][key]))
    return len(c)>=2 and sum(1 for v in c.values() if v>=5)>=2
def kap(a_map,b_map,fa,fb=None):
    fb=fb or fa; jj=[i for i in ids if i in b_map]
    k,n=T.kappa([a_map[i][fa] for i in jj],[b_map[i][fb] for i in jj]); return (k if n>=15 else None),n
OR={i:{'schweif_oder':('j' if 'j' in (C[i]['halteschnur'],C[i]['freier_schweif']) else ('n' if C[i]['halteschnur']=='n' and C[i]['freier_schweif']=='n' else '?'))} for i in ids}
zul=[];vorl=[]
for f in T.FE:
    d=out['merkmale'][f]
    b1=d['kappa_k1k2'] is not None and d['kappa_k1k2']>=0.70
    pruef=[]
    if f in ('halteschnur','freier_schweif'):
        if stolfi_ok('schweif_oder'):
            k,n=kap(OR,G,'schweif_oder'); pruef.append(('Stolfi (ODER)',k,n))
        if D:
            k,n=kap(C,D,f); pruef.append(('Denis',k,n))
    elif f in ('kleid','brueste','strahlen') and stolfi_ok(f):
        k,n=kap(C,G,f); pruef.append(('Stolfi',k,n))
    elif D:
        k,n=kap(C,D,f); pruef.append(('Denis',k,n))
    have=[p for p in pruef if p[1] is not None]
    need_denis=f in ('halteschnur','freier_schweif')
    if not have: b2='vorläufig'
    elif any(p[1]<0.60 for p in have): b2=False
    elif need_denis and not any(p[0]=='Denis' for p in have): b2='vorläufig'
    else: b2=True
    # Streuung
    S=defaultdict(list)
    for i in ids:
        if not M(C[i][f]): S[(byid[i]['page'],byid[i]['ring_ord'])].append(C[i][f])
    pages={p for (p,_),v in S.items() if len(v)>=4 and 1-Counter(v).most_common(1)[0][1]/len(v)>=0.15}
    b3=len(pages)>=6
    d.update(mensch=[dict(quelle=q,kappa=k,n=n) for q,k,n in pruef],b1_kappa=b1,b2_mensch=b2,b3_streuung=b3,seiten_mit_streuung=len(pages),
             verteilung_konsens=dict(Counter(C[i][f] for i in ids)))
    if b1 and b3 and b2 is True: zul.append(f)
    elif b1 and b3 and b2=='vorläufig': vorl.append(f)
    print(f'{f:15s} κ12={d["kappa_k1k2"]} mensch={[(q,k,n) for q,k,n in pruef]} streuung={len(pages)} → {"ZUGELASSEN" if f in zul else ("vorläufig" if f in vorl else "nein")}')
out['zugelassen']=zul+vorl; out['davon_vorlaeufig']=vorl
out['abbruch']=len(out['zugelassen'])<2
json.dump(out,open(os.path.join(T.BASE,'data','zulassung.json'),'w'),ensure_ascii=False,indent=1)
print('zugelassen',zul,'vorläufig',vorl,'Abbruch' if out['abbruch'] else '')
