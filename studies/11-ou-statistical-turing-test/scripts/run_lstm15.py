"""L6 LSTM with Ou's full 15 epochs (code settings, = gen_ou_neural.lstm), resumable: checkpoint after every epoch
(model, optimizer, RNG states, losses) to OU_CKPT. Resuming changes the shuffle order vs. an uninterrupted run
(same distribution). Output OU_TMP/neural_lstm15.pkl.gz with key L6_lstm_15ep."""
import os,time,pickle,gzip,torch,torch.nn as nn,numpy as np
from torch.utils.data import DataLoader
import gen_ou_neural as g
CK=os.environ.get('OU_CKPT','lstm15_ckpt.pt'); EP=g.EP_L
enc=[g.c2i[c] for c in g.cs]; ld=DataLoader(g.CharDS(enc,100),batch_size=256,shuffle=True)
m=g.CharLSTM(g.V,256,2); opt=torch.optim.Adam(m.parameters(),lr=1e-3); cr=nn.CrossEntropyLoss(); ep0=0; losses=[]
if os.path.exists(CK):
    s=torch.load(CK,weights_only=False); m.load_state_dict(s['m']); opt.load_state_dict(s['o']); ep0=s['ep']; losses=s['loss']; torch.set_rng_state(s['rng'])
    print('resume after epoch',ep0,losses,flush=True)
t=time.time()
for ep in range(ep0,EP):
    m.train(); tl=0
    for x,y in ld:
        opt.zero_grad(); lg,_=m(x); l=cr(lg.reshape(-1,g.V),y.reshape(-1)); l.backward(); nn.utils.clip_grad_norm_(m.parameters(),1.0); opt.step(); tl+=l.item()
    losses.append(tl/len(ld)); torch.save(dict(m=m.state_dict(),o=opt.state_dict(),ep=ep+1,loss=losses,rng=torch.get_rng_state()),CK+'.tmp'); os.replace(CK+'.tmp',CK)
    print('LSTM ep',ep+1,round(losses[-1],4),round((time.time()-t)/60,1),'min',flush=True)
m.eval(); torch.manual_seed(300); np.random.seed(300); R,N=g.R,g.N
inp=torch.tensor([[g.c2i[c] for c in g.cs[:100]]]*R); outs=[[] for _ in range(R)]; cur=[[] for _ in range(R)]
with torch.no_grad():
    _,st=m(inp); last=inp[:,-1:]
    while min(len(o) for o in outs)<N:
        lg,st=m(last,st); p=torch.softmax(lg[:,-1]/0.8,-1); nx=torch.multinomial(p,1); last=nx
        for b,ci in enumerate(nx[:,0].tolist()):
            c=g.i2c[ci]
            if c==' ':
                if len(cur[b])>=2: outs[b].append(''.join(cur[b]))
                cur[b]=[]
            else: cur[b].append(c)
pickle.dump({'L6_lstm_15ep':[o[:N] for o in outs],'_losses':losses},gzip.open(os.path.join(g.TMP,'neural_lstm15.pkl.gz'),'wb')); print('fertig',flush=True)
