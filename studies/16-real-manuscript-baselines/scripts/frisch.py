"""Frische Handschriften fuer PLAN Abschnitt 2 und Lauf (gleiche Kennzahlen wie rand.py). Aufruf: frisch.py AUSGABE"""
import sys,os,re,glob,json
A=sys.argv[1]; sys.argv=['rand.py',A]
import rand,hss,zz
from multiprocessing import Pool
D=os.environ['LI_DL']
def nbg(b,ab):
    roh=[];pg='?'
    for l in open(f'{D}/17193069/Band{b}_combined.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if re.match(r'^\d{4}_Rst',l): pg=l; continue
        if ab: l=re.sub(r'<ex>.*?</ex>','',l)
        t=re.sub(r'<[^>]+>','',l).strip()
        if t: roh.append((pg,t,False))
    return hss.fertig(roh)
def kap(f):
    s=open(f,encoding='utf-8').read(); i=s.find('<body')
    if i<0: return []
    s=s[i:]; s=re.sub(r'<(note|del|fw|desc)\b[^>]*>.*?</\1>','',s,flags=re.S); roh=[];pg=0
    s=re.sub(r'\s+',' ',s); s=re.sub(r'<(pb|cb)\b[^>]*>','\x02',s); s=re.sub(r'<lb[^>]*break="no"[^>]*>','\x01\x04',s); s=re.sub(r'<lb\b[^>]*>','\x04',s); s=re.sub(r'<[^>]+>','',s)
    for t in s.split('\x04'):
        k=t.count('\x02'); pg+=k; wb='\x01' in t; t=re.sub('[\x01\x02]',' ',t).strip()
        if t: roh.append((pg,t,wb))
    return hss.fertig(roh)
def marie():
    roh=[]
    for f in sorted(glob.glob(D+'/13757090/data/mss1*/*/mss1*.xml'))+sorted(glob.glob(D+'/13757090/data/mss2*/*/*.xml')):
        if 'METS' in f: continue
        s=open(f,encoding='utf-8').read(); u='comptes' if 'mss1' in f else 'vaillant'
        for l in re.findall(r'<TextLine.*?</TextLine>',s,flags=re.S):
            c=' '.join(re.findall(r'CONTENT="([^"]*)"',l)) or ' '.join(re.findall(r'<Unicode>([^<]*)',l)[:1])
            if c.strip(): roh.append((f,c,False))
    return hss.fertig(roh)
if __name__=='__main__':
    Q={}
    for b in range(6,15): Q[f'nbg-Band{b:02d}/ab']=nbg(b,True)[2000:6000]
    Q['wauchier/ab']=hss.alto(D+'/7506657/CremmaLab_alto/wauchier/alto_abbr/without-norm') or []
    Q['rechnungen/ab']=marie()
    for f in sorted(glob.glob(D+'/17533798/*.xml')): Q['kap-'+os.path.basename(f)[:-4]]=kap(f)
    J=[(k,[x['ws'] for x in z][:4000],[x['p'] for x in z][:4000],False) for k,z in Q.items() if sum(len(x['ws'])>=4 for x in z)>=150]
    print('Texte',len(J),{k:len(v) for k,v in Q.items() if not k.startswith('kap')})
    alt=zz.ZL; 
    with Pool(4) as p: R=[r for r in p.imap(rand.job,J) if r['mittel']]
    json.dump(R,open(A,'w'),indent=1,ensure_ascii=False)
    import numpy as np
    for r in R:
        if not r['name'].startswith('kap'): print(r['name'],r['bloecke'],'L_end %.0f L_anf %.0f len_anf %.2f senkr %.2f z %.1f'%(r['mittel']['L_end'],r['mittel']['L_anf'],r['mittel']['len_anf'],r['senkr']['oe'],r['senkr']['z']),r['mittel']['_g'][:20],'|',r['mittel']['_ga'][:20])
    K=[r for r in R if r['name'].startswith('kap')]
    for k in('L_end','L_anf','len_anf','max_end','max_anf'): x=np.array([r['mittel'][k] for r in K]); print(k,'Kapitularien n',len(x),'Median %.2f 90%% %.2f max %.2f'%(np.median(x),np.quantile(x,.9),x.max()))
    x=np.array([r['senkr']['oe'] for r in K]);print('senkr Median %.2f 10%% %.2f min %.2f'%(np.median(x),np.quantile(x,.1),x.min()))
    print('L_anf>=500:',[(r['name'],round(r['mittel']['L_anf']),r['mittel']['_ga'],r['zeilen']) for r in R if r['mittel']['L_anf']>=500])
    print('L_end>=235:',sum(r['mittel']['L_end']>=235 for r in R),[(r['name'],round(r['mittel']['L_end']),r['mittel']['_g']) for r in R if r['mittel']['L_end']>=235][:12])
    print('senkr:',[(r['name'],round(r['senkr']['oe'],2),round(r['senkr']['z'],1)) for r in R if r['senkr']['oe']<=.6 and r['senkr']['z']<-4])
