"""Plan 7 (Kanalsuche B, Teiltext KS_SUBL, Null G_B aus KS_GPARFILE), abgeleitet aus k5. Kanalsuche 5 (Null G, GPAR). Ursprünglich Schritt 4: M4-Löser auf festgelegten Kanälen, 8 Sprachen. Voynich + Modell-D-Nulltexte (Saaten 10000+i wie s2_null).
Aufruf: python3 s4_m4.py KANAL[,KANAL..] NNULL RESTARTS WORKERS
Abweichung vom Plan (Rechenzeit, siehe ERGEBNIS.md): Neustarts und Zahl der Nulltexte per Argument reduziert; Voynich und Null gleich behandelt."""
import sys,json,time
from multiprocessing import Pool
from basis import *; from kanaele import extract; from messung import encode
from loeser import evaluate
import korpus
V=voynich_sub(); nW=sum(len(l) for p in V for l in p['lines'])
NG={}
def ng(l):
    if l not in NG: NG[l]=korpus.NGram(l)
    return NG[l]
from kanaele import N2CH
import random as _r
def seqs_for(src,chn,pages_filter=None):
    T=V if (src=='V' or str(src).startswith('P')) else fill(genGsub_words(nW,10000+src),V)
    if pages_filter is not None: T=[p for p in T if pages_filter(p)]
    if chn in N2CH: seqs=extract(T,wordch=[])[chn]
    else: seqs=extract(T,words_only=True,wordch=[chn.replace('_innen','')])[chn]
    if str(src).startswith('P'):   # N2-Null: seiteninterne Permutation der Voynich-Folge
        rr=_r.Random(int(src[1:])); seqs=[rr.sample(list(s),len(s)) for s in seqs]
    return encode(seqs)
def job(a):
    src,chn,lang,restarts=a
    codes,n,_=seqs_for(src,chn)
    r=evaluate(codes,n,ng(lang),restarts=restarts,seed=3)
    probe=None
    if src=='V':
        from loeser import Problem,solve,decode
        probe=''.join(r['key'][x] for x in codes[0][:80].tolist())
    return dict(src=src,ch=chn,lang=lang,S4a=r['S4a'],S4b=r['S4b'],S4b_sh=r['S4b_sh'],ll=r['ll'],probe=probe)
if __name__=='__main__':
    chs=sys.argv[1].split(','); nn=int(sys.argv[2]); rs=int(sys.argv[3]); wk=int(sys.argv[4])
    jobs=[(s,c,l,rs) for c in chs for l in korpus.LANGS for s in ['V']+([f'P{i}' for i in range(nn)] if c in N2CH else list(range(nn)))]
    fn=sys.argv[5] if len(sys.argv)>5 else 's4_m4.json'
    out=[];t=time.time()
    with Pool(wk) as p:
        for r in p.imap_unordered(job,jobs):
            out.append(r); print(len(out),'/',len(jobs),round(time.time()-t),r['src'],r['ch'],r['lang'],round(r['S4a'],3),round(r['S4b'],3),flush=True)
            json.dump(out,open(fn,'w'))
