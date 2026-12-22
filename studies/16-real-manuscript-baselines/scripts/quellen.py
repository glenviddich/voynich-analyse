"""Echte Rezeptbuecher und Listen als Kontrolltexte fuer Test W und V (ergaenzt w_paare.text).
RB:a+b = Fliesstext der Handschriften (CoReMA, normalisiert); ZU:n = nur Zutaten in Reihenfolge (Handschriftenfolge gedreht um n);
TI:n = nur Rezepttitel; NA = Listenkapitel der Vulgata (Geschlechter, Lager, Orte). Zusatz ~kz = stark gekuerzt (max. 3 Buchstaben, Vokale nach dem 1. weg).
Zusatz |... wie w_paare (Verschreiber, hK Wortcode, naibbe). Env LI_DL."""
import os,re,glob
import w_paare as w
D=os.environ['LI_DL']; NEED=sum(w.LEN)
WORT=re.compile(r'[^\W\d_]+')
def body(m):
    s=open(f'{D}/corema_r/{m}.xml',encoding='utf-8').read(); return s[s.find('<body'):]
ALLE=[m for m in sorted(os.path.basename(f)[:-4] for f in glob.glob(D+'/corema_r/*.xml')) if os.path.getsize(f'{D}/corema_r/{m}.xml')>2000]
def strip(x): return WORT.findall(re.sub(r'<[^>]+>','',re.sub(r'<note.*?</note>','',x,flags=re.S)).lower())
LIST={'GEN':(5,10,11,36,46),'EXO':(6,25,26,27,28,35,36,37,38,39),'NUM':(1,2,3,4,7,13,26,28,29,33,34),'DEU':(14,),'LEV':(11,),
 'JOS':(12,13,15,16,17,18,19,20,21),'2CH':(3,4,11,17,31),'EZK':(27,40,41,48),'2SA':(23,),'1KI':(4,),'1CH':(1,2,3,4,5,6,7,8,9,11,12,14,15,16,23,24,25,26,27),'EZR':(2,8,10),'NEH':(3,7,10,11,12)}
def rein(name):
    a,_,b=name.partition(':')
    if a=='RB': ws=[x for m in b.split('+') for x in strip(body(m))]
    elif a in('ZU','TI'):
        k=int(b)*5; tag={'ZU':'ingredient','TI':'title'}[a]; ws=[]
        for m in ALLE[k:]+ALLE[:k]:
            for x in re.findall(rf'<{tag}\b[^>]*>(.*?)</{tag}>',body(m),flags=re.S): ws+=strip(x)
    elif a=='NA':
        t=open(os.path.join(os.environ['KS_BIB'],'Latin.xml'),encoding='utf-8').read(); ws=[]
        for bk,chs in LIST.items():
            for c in chs: ws+=WORT.findall(' '.join(re.findall(rf"<seg id='b\.{bk}\.{c}\.\d+'[^>]*>([^<]*)",t)).lower())
    return ws
def kz(x): 
    y=x[0]+re.sub('[aeiouyäöüůæœ]','',x[1:]); return y[:3]
_alt=w.text
def text(name):
    a=name.split('|')[0]
    if a[:3] not in('RB:','ZU:','TI:','NA:'): return _alt(name)
    ws=rein(a.replace('~kz',''))
    if '~kz' in a: ws=[kz(x) for x in ws]
    roh=len(ws)
    m=name.split('|')
    if len(m)>1 and m[1].startswith('naibbe'):
        import sys,random,unicodedata; sys.path.insert(0,os.environ['CH_SKRIPTE']); import naibbe
        ws=[''.join(c for c in unicodedata.normalize('NFD',x.replace('ß','ss')) if 'a'<=c<='z') for x in ws]; ws=[x for x in ws if x]
        c=naibbe.ciphertext(ws[:60000],NEED,seed=3,deck=52)
        if len(c)<NEED: raise ValueError(f'zu kurz {len(c)}')
        return w.cut(c[:NEED]),True
    if roh<NEED: raise ValueError(f'zu kurz {roh} < {NEED}')
    if len(m)>1 and m[1][0]=='h':
        merk=w.gut; w.gut=lambda f,s:ws; r=_alt('Culpeper|'+m[1]) ; w.gut=merk; return r
    if len(m)>1: ws=w.verschreib(ws,float(m[1]),7)
    return w.cut(ws[:NEED]),False
w.text=text
if __name__=='__main__':
    print('noetig',NEED,'Hss',len(ALLE))
    for n in ('RB:wo7','RB:wo8','RB:bs1+k1','RB:gr1+h2','RB:w1+so1','RB:er2+b4','RB:wo1+wo3+wo10','RB:wo9+m11','ZU:0','TI:0','NA:0'):
        x=rein(n); print(n,len(x),'Typen in 33k',len(set(x[:NEED])),' '.join(x[1000:1025]))
