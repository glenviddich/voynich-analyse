"""C1-Ursache, Teil a: Gruppenwechsel aufeinanderfolgender Zeilenanfänge unter verschiedenen Nullmodellen und Teilmengen."""
import zz,numpy as np,collections,json,sys
L=zz.lines(); rng=np.random.default_rng(5)
G1={'o','d','s','ch','sh','l'}
def g(d): return 'V' if d['ft'] in G1 else ('y' if d['ft']=='y' else 'K')
for d in L: d['g']=g(d); d['pc']=('F' if d['pos']==0 else ('E' if d['last'] else ('2' if d['pos']==1 else 'M')))
pages=collections.defaultdict(list)
for i,d in enumerate(L): pages[d['page']].append(i)
def pairs(sel):
    """Paare (i-1,i) auf gleicher Seite, beide erfüllen sel."""
    P=[]
    for idx in pages.values():
        for a,b in zip(idx,idx[1:]):
            if sel(L[a],L[b]): P.append((a,b))
    return P
def stat(P,lab):
    return np.mean([lab[a]==lab[b] for a,b in P])
def test(P,key='g',strata=lambda d:d['page'],nperm=1000):
    lab=np.array([d[key] for d in L],dtype=object); obs=stat(P,lab)
    groups=collections.defaultdict(list)
    for i,d in enumerate(L): groups[strata(d)].append(i)
    sims=[]
    for _ in range(nperm):
        l2=lab.copy()
        for idx in groups.values():
            v=l2[idx]; rng.shuffle(v); l2[idx]=v
        sims.append(stat(P,l2))
    sims=np.array(sims)
    return dict(n=len(P),gleich=round(float(obs),4),erw=round(float(sims.mean()),4),diff=round(float(obs-sims.mean()),4),p_klein=float((1+(sims<=obs).sum())/(nperm+1)))
MID=lambda a,b:b["pos"]>=2 and not b["last"] and a["pos"]>=1
if __name__=='__main__':
  out={}
  ALL=lambda a,b:True
  SAMEPAR=lambda a,b:b['pos']>0
  MID=lambda a,b:b['pos']>=2 and not b['last'] and a['pos']>=1
  out['alle_Seite']=test(pairs(ALL))
  out['im_Absatz']=test(pairs(SAMEPAR))
  out['im_Absatz_Strata_Seite+Pos']=test(pairs(SAMEPAR),strata=lambda d:(d['page'],d['pc']))
  out['nur_Mitte(pos>=2,nicht_letzte)']=test(pairs(MID))
  out['nur_Mitte_Strata_Seite+Pos']=test(pairs(MID),strata=lambda d:(d['page'],d['pc']))
  out['Erstwort_im_Absatz']=test(pairs(SAMEPAR),key='fw')
  out['Erstwort_Mitte']=test(pairs(MID),key='fw')
  out['ft_Mitte']=test(pairs(MID),key='ft')
  # ohne Zeilen mit Zeichnungslücke / Sonderloci
  CLEAN=lambda a,b:MID(a,b) and not a['gap'] and not b['gap'] and a['loc']=='P0' and b['loc']=='P0' and b['sep']=='+' and a['sep']=='+' and not a['unclear0'] and not b['unclear0']
  out['Mitte_ohne_Luecken_Sonderloci']=test(pairs(CLEAN))
  GAP=lambda a,b:MID(a,b) and (a['gap'] or b['gap'])
  out['Mitte_mit_Luecke']=test(pairs(GAP))
  for k,f in [('A',lambda d:d['L']=='A'),('B',lambda d:d['L']=='B')]+[('H'+h,(lambda h:lambda d:d['H']==h)(h)) for h in '12345']+[('I_'+i,(lambda i:lambda d:d['I']==i)(i)) for i in 'HSBPTC']:
      out['Mitte/'+k]=test(pairs(lambda a,b,f=f:MID(a,b) and f(b)),nperm=500)
  for k,v in out.items(): print(k,v,flush=True)
  print(collections.Counter((d['pc'],d['g']) for d in L))   # Gruppenanteile je Position
  json.dump(out,open('c1a.json','w'),indent=1)
