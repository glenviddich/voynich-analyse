"""Rest der P2-Kontrollen nach Zeitabbruch des ersten Laufs (p2_kontrollen.py, Ausgabe bis 'verrauscht thema' erhalten,
übernommen in daten/p2_kontrollen.json): verrauscht/frei (50) + Negativkontrolle Modell D (100). Eigener Seed-Versatz."""
import os,sys
from p2_kontrollen import *
import p2_kontrollen as k
k.rng=np.random.default_rng(SEED+30); k.prng.seed(SEED+30)
wins=Counter()
for r in range(50):
    st=k.prng.randrange(0,len(LW)-NW-1); ls=fill(LW[st:st+NW]); fl=implant(ls,'frei',True); it=iter([f for x in fl for f in x])
    Te,_=eligible(table(ls,lambda w:(w,next(it)))); wins[verdict(analyse(Te,k.rng))]+=1
print('verrauscht frei',dict(wins),flush=True)
sys.path.insert(0,os.path.join(HERE,'..','..','03-channel-search-and-generators','scripts')); import basis
hits=0
for r in range(100):
    g=basis.GenD(SEED+1000+r); ls=fill([g.step() for _ in range(NW)])
    Te,_=eligible(table(ls,vdecomp)); rr=analyse(Te,k.rng,with_share=False,factors=('thema',)); hits+=rr['thema']['p']<0.00125
print('negD',hits/100,flush=True)
save('p2_kontrollen_rest.json',dict(verrauscht_frei=dict(richtig=wins['nichts']/50,sieger=dict(wins)),negativ_D=dict(laeufe=100,thema_signifikant=hits/100)))
