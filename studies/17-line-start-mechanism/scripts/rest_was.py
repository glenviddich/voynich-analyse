"""Welche ch/sh-Reste sind am Zeilenanfang haeufiger/seltener als innen? Mit 'nackt+davor' zusammen = Bilanz je Anfangsfolge."""
import zz; from collections import Counter; from bank import art,tok,L
for h in '123':
    f=lambda w:'.'.join(tok(w)[:3]); I=[w for d in L if d['H']==h and not d['gap'] for w in d['ws'][2:-1] if art(w)[0]=='nackt']; A=[(art(d['ws'][0])[0],d['ws'][0]) for d in L if d['H']==h and d['pos']>0 and not d['unclear0']]
    n=[w for a,w in A if a=='nackt']; r=[w[len(tok(w)[0]):] for a,w in A if a=='davor']; ci,cn,cr=(Counter(map(f,x)) for x in(I,n,r)); N=len(n)+len(r)
    print('Hand',h,'(Folge: erwartet aus innen, nackt, mit Glyph)',[(k,round(v/len(I)*N,1),cn[k],cr[k]) for k,v in ci.most_common(14)])
