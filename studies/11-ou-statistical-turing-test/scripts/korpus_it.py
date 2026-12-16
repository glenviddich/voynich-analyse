"""IT2a-Parser nach Ou (2026), so nah wie rekonstruierbar (corpus_utils.py fehlt im Ou-Repo).
Regeln laut Paper 3.1: unsichere Lesungen raus, Marker raus, Tokens < 2 Zeichen raus.
Liefert: Wortliste, Records (folio, words, currier, section) in Textreihenfolge.
Pfad: Umgebungsvariable OU_IT (Default ../data/IT2a-n.txt)."""
import os,re
from collections import Counter
HERE=os.path.dirname(os.path.abspath(__file__))
IT=os.environ.get('OU_IT',os.path.join(HERE,'..','data','IT2a-n.txt'))
# $I-Kennung -> Ous fünf Abschnitte (eigene Zuordnung, Ou nennt keine)
SEC={'H':'Herbal','A':'Astronomical','Z':'Astronomical','C':'Astronomical','B':'Biological','P':'Pharmaceutical','S':'Recipes','T':'Recipes'}
def load(path=IT,loci='all',minlen=2,modus='ou'):
    """modus='ou': <-> (Bildunterbrechung) wird GELÖSCHT, '?' aus Wörtern entfernt -> trifft Ous 36.375/8.474 (36.374/8.473).
    modus='sauber': <-> = Wortgrenze, Wörter mit '?' verworfen."""
    meta={};recs=[]
    for line in open(path,encoding='utf-8',errors='replace'):
        m=re.match(r'^<(f\d+[rv]\d*)>\s+<!(.*)>',line)
        if m: meta[m.group(1)]=dict(re.findall(r'\$(\w)=(\w+)',m.group(2))); continue
        m=re.match(r'^<(f\d+[rv]\d*)\.(\d+),([@&+=~*-])(\w+)>\s*(.*)$',line.rstrip())
        if not m: continue
        f,n,_,loc,txt=m.groups()
        if loci=='P' and not (loc.startswith('P') or loc=='Cc'): continue
        if modus=='ou':
            txt=txt.replace('<->',''); txt=re.sub(r'<[^>]*>','',txt)
            ws=[re.sub(r'[^a-z]','',w) for w in txt.split('.')]
        else:
            txt=re.sub(r'<->','.',txt); txt=re.sub(r'<[^>]*>','',txt)
            ws=[w for w in re.split(r'[.,]+',txt) if re.fullmatch(r'[a-z]+',w)]
        ws=[w for w in ws if len(w)>=minlen]
        if not ws: continue
        md=meta.get(f,{})
        recs.append(dict(folio=f,line=int(n),loc=loc,words=ws,currier=md.get('L','?'),section=SEC.get(md.get('I','?'),'?'),hand=md.get('H','?'),I=md.get('I','?')))
    words=[w for r in recs for w in r['words']]
    return words,recs
if __name__=='__main__':
    for mo in ('ou','sauber'):
        w,r=load(modus=mo); lo=mo
        print(lo,'Tokens',len(w),'Typen',len(set(w)),'(Ou: 36375 / 8474)')
        print('  Abschnitte',Counter(x['section'] for x in r for _ in x['words']))
        print('  Currier',Counter(x['currier'] for x in r for _ in x['words']))
