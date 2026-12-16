"""Follow-up 3: Ou's L6 character LSTM with the full 15 epochs of his code (run_lstm15.py; the first replication
stopped after 4 epochs for CPU time). Measured like b3 (setting it_ou, Ou's 8 metrics, 30 runs) plus the KS readings
of ks_varianten.py. Env OU_TMP = folder with neural_lstm15.pkl.gz.  -> ../data/c6_lstm15.json"""
import os,sys,json,pickle,gzip
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import b1_ou_modelle as b1, ks_varianten as KV
if __name__=='__main__':
    w,r,B=b1.basis('it_ou'); b1._B=B; d=pickle.load(gzip.open(os.path.join(os.environ['OU_TMP'],'neural_lstm15.pkl.gz')))
    runs=d['L6_lstm_15ep']; name,res=b1._measure(('L6_lstm_15ep',runs))
    bv=[KV.block_values([x for x in run if len(x)>=2][:B.N]) for run in runs]
    res['ks_M2M3']=KV.evaluate([x['M2'] for x in res['laeufe']],[x['M3'] for x in res['laeufe']],[v for b in bv for v in b[0]],[v for b in bv for v in b[1]],B,KV.block_values(w))
    res['train_loss']=d['_losses']
    old=json.load(open(os.path.join(b1.D,'b3_neural.json')))['modelle']['L6_lstm']
    json.dump(dict(meta=dict(epochs=len(d['_losses']),hinweis='Ou code settings, 15 epochs, resumed from per-epoch checkpoints'),L6_lstm_15ep=res,L6_lstm_4ep=dict(n_pass=old['n_pass'],D=old['D'],mittel=old['mittel'])),open(os.path.join(b1.D,'c6_lstm15.json'),'w'),indent=1)
    for k,x in (('15 ep',res),('4 ep',old)):
        a=x['mittel']; print(k,f"{x['n_pass']}/8 D={x['D']:.2f}",{kk:round(a[kk],3) for kk in ('slope','slope500','M2','M3','M4','ks_D','M6','M7','M8_sig')},x.get('pruef'),x.get('M8_mit_eigener_basis'))
    print('loss',[round(v,3) for v in d['_losses']]); print({k:{kk:v[kk] for kk in ('V0_p','V1_p','V2_p','code_pass')} for k,v in res['ks_M2M3'].items()})
