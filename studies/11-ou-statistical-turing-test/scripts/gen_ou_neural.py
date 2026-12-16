"""Ous L6 (Zeichen-LSTM) und L7 („GPT-2") nach yangou2012/voynich_stt src/03b + 03c, Einstellungen wie im CODE
(nicht wie im Paper): LSTM 2x256, Dropout 0,2, 15 Epochen, Batch 256, Seq 100, Adam 1e-3, Temperatur 0,8.
L7 = kleines GPT-2 (6 Schichten, 256 dim, 8 Köpfe, ~5 Mio. Parameter) VON NULL trainiert, Zeichen-Tokenizer, 10 Epochen, Block 512,
AdamW 5e-4; Erzeugung wie 03c in 480-Token-Stücken ab BOS, decode() + split(' '), Wörter >=2.
BEFUND: Ous decode() setzt zwischen jedes Zeichen ein Leerzeichen -> split(' ') ergibt nur Einzelzeichen -> 0 Wörter -> Lauf komplett mit
random.choices(Voynich-Wörter) aufgefüllt, d. h. Ous L7 ist im Code ein Unigramm-Modell. Standard hier: repariert (OU_GPT_FIX=1).
Abweichung: Erzeugung gebündelt (mehrere Folgen parallel) statt einzeln – gleiche Verteilung.
Aufruf: python3 gen_ou_neural.py  (Korpus it_ou). Ausgabe OU_TMP/neural_laeufe.pkl.gz"""
import os,sys,time,pickle,gzip,random,tempfile
from pathlib import Path
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,torch,torch.nn as nn
from torch.utils.data import Dataset,DataLoader
import korpus_it
TMP=os.environ.get('OU_TMP','/tmp'); R=int(os.environ.get('OU_RUNS','30')); EP_L=int(os.environ.get('OU_EP_LSTM','15')); EP_G=int(os.environ.get('OU_EP_GPT','10'))
FIX=os.environ.get('OU_GPT_FIX','1')=='1'   # 1 = decode repariert (Zeichen ohne eingefügte Leerzeichen); 0 = wie Ou (liefert 0 Wörter -> Auffüllung = Unigramm)
torch.set_num_threads(int(os.environ.get('OU_THREADS','4')))
words,_=korpus_it.load(korpus_it.IT,modus='ou'); N=len(words); torch.manual_seed(42)
cs=' '.join(words); chars=sorted(set(cs)); c2i={c:i for i,c in enumerate(chars)}; i2c={i:c for c,i in c2i.items()}; V=len(chars)
class CharDS(Dataset):
    def __init__(s,d,L): s.d=d; s.L=L
    def __len__(s): return len(s.d)-s.L
    def __getitem__(s,i): return torch.tensor(s.d[i:i+s.L]),torch.tensor(s.d[i+1:i+s.L+1])
class CharLSTM(nn.Module):
    def __init__(s,V,h,l): super().__init__(); s.embed=nn.Embedding(V,h); s.lstm=nn.LSTM(h,h,l,batch_first=True,dropout=0.2); s.fc=nn.Linear(h,V)
    def forward(s,x,st=None): o,st=s.lstm(s.embed(x),st); return s.fc(o),st
def lstm():
    enc=[c2i[c] for c in cs]; ld=DataLoader(CharDS(enc,100),batch_size=256,shuffle=True)
    m=CharLSTM(V,256,2); opt=torch.optim.Adam(m.parameters(),lr=1e-3); cr=nn.CrossEntropyLoss(); t=time.time()
    for ep in range(EP_L):
        tl=0
        for x,y in ld:
            opt.zero_grad(); lg,_=m(x); l=cr(lg.reshape(-1,V),y.reshape(-1)); l.backward(); nn.utils.clip_grad_norm_(m.parameters(),1.0); opt.step(); tl+=l.item()
        print('LSTM ep',ep+1,round(tl/len(ld),4),round((time.time()-t)/60,1),'min',flush=True)
    m.eval(); torch.manual_seed(300); np.random.seed(300)
    seed=cs[:100]; inp=torch.tensor([[c2i[c] for c in seed]]*R)
    outs=[[] for _ in range(R)]; cur=[[] for _ in range(R)]
    with torch.no_grad():
        _,st=m(inp); last=inp[:,-1:]
        while min(len(o) for o in outs)<N:
            lg,st=m(last,st); p=torch.softmax(lg[:,-1]/0.8,-1); nx=torch.multinomial(p,1); last=nx
            for b,ci in enumerate(nx[:,0].tolist()):
                c=i2c[ci]
                if c==' ':
                    if len(cur[b])>=2: outs[b].append(''.join(cur[b]))
                    cur[b]=[]
                else: cur[b].append(c)
    return [o[:N] for o in outs]
def gpt():
    from transformers import GPT2LMHeadModel,GPT2Config,PreTrainedTokenizerFast
    from tokenizers import Tokenizer; from tokenizers.models import BPE; from tokenizers.trainers import BpeTrainer; from tokenizers.pre_tokenizers import Split
    tp=Path(tempfile.mktemp(suffix='.txt')); tp.write_text(cs,encoding='utf-8')
    tk=Tokenizer(BPE(unk_token='[UNK]')); tk.pre_tokenizer=Split('','isolated')
    tk.train([str(tp)],BpeTrainer(vocab_size=len(chars)+4,special_tokens=['[PAD]','[BOS]','[EOS]','[UNK]'],min_frequency=1))
    T=PreTrainedTokenizerFast(tokenizer_object=tk,bos_token='[BOS]',eos_token='[EOS]',pad_token='[PAD]',unk_token='[UNK]')
    cfg=GPT2Config(vocab_size=len(T),n_positions=512,n_embd=256,n_layer=6,n_head=8,bos_token_id=T.bos_token_id,eos_token_id=T.eos_token_id)
    m=GPT2LMHeadModel(cfg); print('GPT params',sum(p.numel() for p in m.parameters()),flush=True)
    ids=T(cs,return_tensors='pt',truncation=False)['input_ids'][0]
    probe=T.decode(ids[:40]); print('decode-Probe:',repr(probe),'| Original:',repr(cs[:40]),flush=True)
    class BD(Dataset):
        def __len__(s): return (len(ids)-1)//512
        def __getitem__(s,i): return ids[i*512:(i+1)*512],ids[i*512+1:(i+1)*512+1]
    ld=DataLoader(BD(),batch_size=32,shuffle=True); opt=torch.optim.AdamW(m.parameters(),lr=5e-4); m.train(); t=time.time()
    for ep in range(EP_G):
        tl=0
        for x,y in ld:
            opt.zero_grad(); l=m(input_ids=x,labels=y).loss; l.backward(); nn.utils.clip_grad_norm_(m.parameters(),1.0); opt.step(); tl+=l.item()
        print('GPT ep',ep+1,round(tl/len(ld),4),round((time.time()-t)/60,1),'min',flush=True)
    m.eval(); outs=[[] for _ in range(R)]; torch.manual_seed(400); B=int(os.environ.get('OU_GPT_BATCH','60')); t=time.time()
    with torch.no_grad():
        while min(len(o) for o in outs)<N:
            need=[b for b in range(R) if len(outs[b])<N]
            g=m.generate(torch.tensor([[T.bos_token_id]]*B),max_new_tokens=480,do_sample=True,temperature=0.8,pad_token_id=T.pad_token_id)
            for k in range(B):
                b=need[k%len(need)]; tx=''.join(T.convert_ids_to_tokens([i for i in g[k].tolist() if i not in T.all_special_ids])) if FIX else T.decode(g[k],skip_special_tokens=True); outs[b].extend(w for w in tx.split(' ') if len(w)>=2)
            print('GPT gen',min(len(o) for o in outs),round((time.time()-t)/60,1),'min',flush=True)
            if (time.time()-t)>3600*float(os.environ.get('OU_GPT_MAXH','3')): break
    rng=random.Random(0)
    for b in range(R):
        if len(outs[b])<N: print('GPT Lauf',b,'aufgefüllt mit',N-len(outs[b]),'Voynich-Wörtern (wie Ou 03b)'); outs[b]+=rng.choices(words,k=N-len(outs[b]))
    return [o[:N] for o in outs],probe
if __name__=='__main__':
    res={}
    if os.environ.get('OU_SKIP_LSTM')!='1': res['L6_lstm']=lstm(); pickle.dump(res,gzip.open(os.path.join(TMP,'neural_laeufe.pkl.gz'),'wb'))
    g,probe=gpt(); res['L7_gpt2']=g; res['_decode_probe']=probe
    pickle.dump(res,gzip.open(os.path.join(TMP,'neural_laeufe.pkl.gz'),'wb')); print('fertig')
