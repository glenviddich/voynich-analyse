"""Zeilenrand des Voynich in der zweiten Umschrift (KS_ZL=IT2a) und Wauchier-Handschrift nachgeholt."""
import sys,os; sys.argv=['x','/dev/null']
import rand,hss
z=hss.alto(os.environ['LI_DL']+'/7506657/CremmaLab_alto/wauchier/alto_abbr/without-norm')
J=list(rand.voynich())+[('wauchier/ab',[x['ws'] for x in z][:4000],[x['p'] for x in z][:4000],False)]
from multiprocessing import Pool
with Pool(4) as p:
    for r in p.imap(rand.job,J):
        if r['mittel']: m=r['mittel']; print(r['name'],r['zeilen'],r['bloecke'],'L_end %.0f L_anf %.0f max_end %.1f len_anf %.2f senkr %.2f z %.1f'%(m['L_end'],m['L_anf'],m['max_end'],m['len_anf'],r['senkr']['oe'],r['senkr']['z']),m['_g'][:12],m['_ga'][:12])
