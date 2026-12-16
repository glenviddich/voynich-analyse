"""P2-Kontrollen (Plan Abschnitt 8) auf der Zeilenstruktur von Hand 1 (gleiche Seiten, Zeilen, Wortzahl je Zeile, Lage).
Positiv: lateinischer Bibeltext (zeilenanfang/bib/Latin.xml, Pfad OP_LAT), je Lauf anderer Startpunkt, o-Markierung nach Regel:
  fuge = nach Vokal-Auslaut des Vorworts, position = Zeilenanfang, thema = feste Wortliste (30 Wörter mit >=20 Vorkommen) auf einer
  zufälligen Hälfte der Seiten, frei = zufällig 30 %. Hauptfassung wörtlich (Regel deterministisch). Empfindlichkeit: verrauscht
  (Bedingung erfüllt 60 %, sonst 20 %; frei 30 %). Je Regel 50 Texte. Richtig = Sieger (p < 0,00125 und größter Anteil) ist der
  eingepflanzte Faktor, bei frei = kein Faktor signifikant.
Negativ: Modell-D-Text (kanalsuche basis.GenD) auf denselben Zeilen, 100 Läufe, Faktor Thema darf in <= 5 % anschlagen."""
import os,re,sys,unicodedata,numpy as np,random
from p2_lines import *; from p2core import *
LAT=os.environ.get('OP_LAT',os.path.join(HERE,'..','..','..','data','external','bib','Latin.xml'))
t=open(LAT,encoding='utf-8').read()
segs=re.findall(r'<seg[^>]*>\s*(.*?)\s*</seg>',t,flags=re.S)
s=unicodedata.normalize('NFD',' '.join(segs).lower()); s=''.join(c for c in s if not unicodedata.combining(c))
LW=re.findall(r'[a-z]+',s)
L1=lines('1'); NW=sum(len(L['words']) for L in L1)
rng=np.random.default_rng(SEED+3); prng=random.Random(SEED+3)
def fill(words):
    out=[];i=0
    for L in L1:
        n=len(L['words']); out.append(dict(page=L['page'],lage=L['lage'],words=[(w,True) for w in words[i:i+n]])); i+=n
    return out
PAGES=sorted({L['page'] for L in L1})
def implant(lines,rule,noisy):
    hi,lo=(0.6,0.2) if noisy else (1.0,0.0)
    if rule=='thema':
        c=Counter(w for L in lines for w,_ in L['words']); cand=[w for w,v in c.items() if v>=20]
        lst=set(prng.sample(cand,min(30,len(cand)))); half=set(prng.sample(PAGES,len(PAGES)//2))
    flags=[]
    for L in lines:
        ws=L['words']; fl=[]
        for i,(w,_) in enumerate(ws):
            if rule=='fuge': cond=i>0 and vowel_end(ws[i-1][0])
            elif rule=='position': cond=i==0
            elif rule=='thema': cond=(w in lst and L['page'] in half)
            else: cond=None
            pr=0.3 if cond is None else (hi if cond else lo)
            fl.append(prng.random()<pr)
        flags.append(fl)
    return flags
def run_pk(noisy,NR=50):
    out={}
    for rule in ('fuge','position','thema','frei'):
        wins=Counter(); conf=0
        for r in range(NR):
            st=prng.randrange(0,len(LW)-NW-1); lines=fill(LW[st:st+NW]); flags=implant(lines,rule,noisy)
            it=iter([f for fl in flags for f in fl])
            T=table(lines,lambda w: (w,next(it)))
            Te,nS=eligible(T); res=analyse(Te,rng,K=NPERM); v=verdict(res); wins[v]+=1
        ok=wins['nichts' if rule=='frei' else rule]/NR
        out[rule]=dict(richtig=ok,sieger=dict(wins))
        print('verrauscht' if noisy else 'wörtlich',rule,out[rule],flush=True)
    out['verwechslung_fuge_position']=(out['fuge']['sieger'].get('position',0)+out['position']['sieger'].get('fuge',0))/(2*NR)
    return out
def main():
    global rng
    res={'positiv_woertlich':run_pk(False),'positiv_verrauscht':run_pk(True)}
    save('p2_kontrollen.json',res)
    # Negativkontrolle Modell D
    sys.path.insert(0,os.environ.get('BL_KS',os.path.join(HERE,'..','..','03-channel-search-and-generators','scripts')))
    import basis
    hits=0;NR=100;ps=[]
    for r in range(NR):
        g=basis.GenD(SEED+1000+r); lines=fill([g.step() for _ in range(NW)])
        T=table(lines,vdecomp); Te,nS=eligible(T)
        rr=analyse(Te,rng,K=NPERM,with_share=False,factors=('thema',)); ps.append(rr['thema']['p']); hits+=rr['thema']['p']<0.00125
    res['negativ_D']=dict(laeufe=NR,thema_signifikant=hits/NR,staemme_mittel=None)
    print('neg D',res['negativ_D'],flush=True)
    save('p2_kontrollen.json',res)
if __name__=='__main__': main()
