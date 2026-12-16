"""Schritt 3: L6/L7 (gen_ou_neural.py) mit Ou-Kennzahlen bewerten, Setting it_ou (wie b1). Zusätzlich L7_code = Ous L7 laut Code
(decode-Fehler -> 0 Wörter -> komplett random.choices(Voynich-Wörter)). Env OU_TMP (Ordner mit neural_laeufe.pkl.gz)."""
import os,sys,json,pickle,gzip,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import b1_ou_modelle as b1
TMP=os.environ['OU_TMP']
if __name__=='__main__':
    w,r,B=b1.basis('it_ou'); res=pickle.load(gzip.open(os.path.join(TMP,'neural_laeufe.pkl.gz')))
    jobs=[(k,v) for k,v in res.items() if not k.startswith('_')]
    rng=random.Random(0); jobs.append(('L7_code_unigramm_auffuellung',[rng.choices(w,k=len(w)) for _ in range(30)]))
    with Pool(4,initializer=b1._init,initargs=('it_ou',)) as p: out=dict(p.map(b1._measure,jobs))
    json.dump(dict(meta=dict(decode_probe=res.get('_decode_probe'),hinweis='LSTM 4 statt 15 Epochen; L7 mit repariertem decode'),modelle=out),open(os.path.join(b1.D,'b3_neural.json'),'w'),indent=1)
    for n,x in out.items():
        a=x['mittel']; print(f"{n:30s} {x['n_pass']}/8 D={x['D']:.2f} pass={''.join('P' if x['pass_'][k] else '.' for k in sorted(x['pass_']))} pruef={x['pruef']} M8eigen={x['M8_mit_eigener_basis']} slope {a['slope']:.3f} s500 {a['slope500']:.3f} M2 {a['M2']:.3f} M3 {a['M3']:.3f} M4 {a['M4']:.3f} ksD {a['ks_D']:.3f} M6 {a['M6']:.3f}")
