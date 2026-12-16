"""Ous 8 STT-Kennzahlen, Funktionen WÖRTLICH aus yangou2012/voynich_stt src/04_stt_battery.py (Stand Klon 29.11.2026),
plus Prüfvarianten (Suffix _alt), die Abweichungen Paper<->Code bzw. Konstruktionsfehler sichtbar machen:
  M1_500   : Zipf-Fit nur Ränge 1–500 (so steht es im Paper; Code fittet alle Ränge)
  M7_eq    : Voynich-Bezugsmatrix ebenfalls aus 5 gleich großen Positionsblöcken (Code: benannte Abschnitte ungleicher Größe)
  M8_sig   : Currier-Klassifikator auf echten Voynich-Folios trainiert, auf synthetische Folio-Stücke angewandt;
             Kennzahl = Streuung (SD) der vorhergesagten P(B). Voynich-Wert per Kreuzvalidierung.
Bestehensregeln = Code (Mittel über Läufe; M2/M3 ±0,10; M8 einseitig delta<0,05)."""
import math,warnings
from collections import Counter,defaultdict
import numpy as np
from scipy import stats
from scipy.spatial.distance import jensenshannon
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import cross_val_score,cross_val_predict
warnings.filterwarnings('ignore')

# ---------------- wörtlich aus Ou 04_stt_battery.py ----------------
def zipf_fit(word_list):
    freq = Counter(word_list)
    sorted_freq = sorted(freq.values(), reverse=True)
    if len(sorted_freq) < 2:
        return 0.0, 0.0
    ranks = np.arange(1, len(sorted_freq) + 1)
    slope, _, r, _, _ = stats.linregress(np.log(ranks), np.log(sorted_freq))
    return float(slope), float(r ** 2)

def conditional_entropy(seq, order=1):
    ctx_counts = defaultdict(Counter)
    for i in range(order, len(seq)):
        ctx = tuple(seq[i - order: i])
        ctx_counts[ctx][seq[i]] += 1
    H = 0.0; total = 0
    for ctx, counter in ctx_counts.items():
        n = sum(counter.values()); total += n
        h_ctx = -sum((c / n) * math.log2(c / n) for c in counter.values())
        H += n * h_ctx
    return H / total if total > 0 else 0.0

def compute_sttr(word_list, window=1000):
    if len(word_list) < window:
        return len(set(word_list)) / len(word_list) if word_list else 0.0
    ttrs = []
    for i in range(0, len(word_list) - window, window // 2):
        chunk = word_list[i: i + window]
        ttrs.append(len(set(chunk)) / window)
    return float(np.mean(ttrs)) if ttrs else 0.0

def compute_npmi_mean(word_list, min_count=5):
    unigram = Counter(word_list); bigram = Counter(zip(word_list[:-1], word_list[1:]))
    total_uni = len(word_list); total_bi = max(len(word_list) - 1, 1)
    values = []
    for (w1, w2), cnt in bigram.items():
        if cnt < min_count: continue
        p_w1 = unigram[w1] / total_uni; p_w2 = unigram[w2] / total_uni; p_bi = cnt / total_bi
        if p_w1 * p_w2 <= 0 or p_bi <= 0: continue
        pmi = math.log2(p_bi / (p_w1 * p_w2))
        npmi = pmi / (-math.log2(p_bi)) if p_bi < 1.0 else 0.0
        values.append(npmi)
    return float(np.mean(values)) if values else 0.0

def js_matrix_5sections(word_lists):
    n = len(word_lists); vocab = sorted(set(w for wl in word_lists for w in wl))
    if not vocab: return np.zeros((n, n))
    def freq_vec(wl):
        c = Counter(wl); tot = max(len(wl), 1)
        return np.array([c.get(w, 0) / tot for w in vocab], dtype=float) + 1e-10
    vecs = [freq_vec(wl) for wl in word_lists]; mat = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j: mat[i][j] = float(jensenshannon(vecs[i], vecs[j]))
    return mat

def currier_cv_accuracy(texts, labels, n_splits=5):
    if len(set(labels)) < 2 or len(texts) < n_splits * 2: return 0.5
    vec = TfidfVectorizer(analyzer='word', ngram_range=(1, 2), max_features=2000)
    X = vec.fit_transform(texts); clf = LogisticRegression(max_iter=1000, C=1.0)
    return float(cross_val_score(clf, X, labels, cv=n_splits, scoring='accuracy').mean())
# ---------------- Ende wörtlich ----------------

SECTIONS=['Herbal','Astronomical','Biological','Pharmaceutical','Recipes']
OFFDIAG=~np.eye(5,dtype=bool)
TOL=dict(M1_slope=0.10,M1_r2=0.05,M2=0.10,M3=0.10,M4=0.02,M5_ks=0.05,M6=0.02,M7=0.05,M8=0.05)

def eq5(words):
    s=len(words)//5; return [words[i*s:(i+1)*s] for i in range(4)]+[words[4*s:]]

def zipf500(words):
    f=sorted(Counter(words).values(),reverse=True)[:500]; r=np.arange(1,len(f)+1)
    sl,_,rr,_,_=stats.linregress(np.log(r),np.log(f)); return float(sl)

class Basis:
    """Voynich-Bezugswerte + Folio-Klassifikator (einmal)."""
    def __init__(self,words,recs):
        self.words=words; self.N=len(words); self.lengths=[len(w) for w in words]
        self.slope,self.r2=zipf_fit(words); self.slope500=zipf500(words)
        self.H1c=conditional_entropy(list(' '.join(words))); self.H1w=conditional_entropy(words)
        self.sttr=compute_sttr(words); self.npmi=compute_npmi_mean(words)
        sec=defaultdict(list)
        for r in recs: sec[r['section']].extend(r['words'])
        self.M7_named=js_matrix_5sections([sec[s] for s in SECTIONS])
        self.M7_eq=js_matrix_5sections(eq5(words))
        fd=defaultdict(list); fc={}
        for r in recs: fd[r['folio']].extend(r['words']); fc[r['folio']]=r['currier']
        fol=[f for f,ws in fd.items() if len(ws)>=20]
        self.texts=[' '.join(fd[f]) for f in fol]; self.lab=[1 if fc[f]=='B' else 0 for f in fol]
        self.n_a=self.lab.count(0); self.n_f=len(fol); self.avg=int(np.mean([len(fd[f]) for f in fol]))
        self.acc=currier_cv_accuracy(self.texts,self.lab)
        # Prüfvariante M8_sig: nur Folios mit bekannter Sprache (A/B)
        fk=[f for f in fol if fc[f] in ('A','B')]
        tk=[' '.join(fd[f]) for f in fk]; lk=[1 if fc[f]=='B' else 0 for f in fk]
        self.vec=TfidfVectorizer(analyzer='word',ngram_range=(1,2),max_features=2000); Xk=self.vec.fit_transform(tk)
        self.clf=LogisticRegression(max_iter=1000,C=1.0).fit(Xk,lk)
        pv=cross_val_predict(LogisticRegression(max_iter=1000,C=1.0),Xk,lk,cv=5,method='predict_proba')[:,1]
        self.acc_known=float(np.mean((pv>0.5)==np.array(lk))); self.sig=float(np.std(pv)); self.n_known=len(fk)
    def summary(self):
        return dict(N=self.N,typen=len(set(self.words)),M1_slope=self.slope,M1_r2=self.r2,M1_slope500=self.slope500,M2=self.H1c,M3=self.H1w,
                    M4=self.sttr,M5_mean=float(np.mean(self.lengths)),M6=self.npmi,M7_named_mean=float(self.M7_named[OFFDIAG].mean()),
                    M7_eq_mean=float(self.M7_eq[OFFDIAG].mean()),M7_voy_selbst_MAD=float(np.mean(np.abs(self.M7_eq[OFFDIAG]-self.M7_named[OFFDIAG]))),
                    M8_acc=self.acc,M8_folios=self.n_f,M8_A_oder_unbekannt=self.n_a,M8_acc_nur_AB=self.acc_known,M8_sig_SD=self.sig,M8_folios_AB=self.n_known)

def run_metrics(w,B):
    """Eine synthetische Wortliste messen (Ous Code-Schritte)."""
    o={}
    o['slope'],o['r2']=zipf_fit(w); o['slope500']=zipf500(w)
    o['M2']=conditional_entropy(list(' '.join(w))); o['M3']=conditional_entropy(w)
    o['M4']=compute_sttr(w)
    ks=stats.ks_2samp(B.lengths,[len(x) for x in w]); o['ks_D']=float(ks.statistic); o['ks_p']=float(ks.pvalue)
    o['M6']=compute_npmi_mean(w)
    m=js_matrix_5sections(eq5(w)); o['M7']=float(np.mean(np.abs(m[OFFDIAG]-B.M7_named[OFFDIAG])))
    o['M7_eq']=float(np.mean(np.abs(m[OFFDIAG]-B.M7_eq[OFFDIAG]))); o['M7_js_mean']=float(m[OFFDIAG].mean())
    cs=max(B.avg,1); nc=min(B.n_f,len(w)//cs); ch=[w[i*cs:(i+1)*cs] for i in range(nc)]
    tx=[' '.join(c) for c in ch if len(c)>=5]; n=len(tx)
    if n>=10:
        na=max(1,min(n-1,round(n*B.n_a/B.n_f))); acc=currier_cv_accuracy(tx,[0]*na+[1]*(n-na))
    else: acc=0.5
    o['M8_delta']=float(B.acc-acc)
    p=B.clf.predict_proba(B.vec.transform(tx))[:,1]; o['M8_sig']=float(np.std(p)); o['M8_fracB']=float(np.mean(p>0.5))
    return o

def bewerten(runs_metrics,B):
    """Mittel über Läufe + Bestehen nach Ous Code; dazu Prüfvarianten."""
    A={k:float(np.mean([r[k] for r in runs_metrics])) for k in runs_metrics[0]}
    S={k:float(np.std([r[k] for r in runs_metrics])) for k in runs_metrics[0]}
    P={}
    P['M1']=abs(A['slope']-B.slope)<TOL['M1_slope'] and abs(A['r2']-B.r2)<TOL['M1_r2']
    P['M2']=abs(A['M2']-B.H1c)<TOL['M2']; P['M3']=abs(A['M3']-B.H1w)<TOL['M3']
    P['M4']=abs(A['M4']-B.sttr)<TOL['M4']; P['M5']=A['ks_p']>0.05
    P['M6']=abs(A['M6']-B.npmi)<TOL['M6']; P['M7']=A['M7']<TOL['M7']; P['M8']=A['M8_delta']<TOL['M8']
    sub=[abs(A['slope']-B.slope)/.10,abs(A['r2']-B.r2)/.05,abs(A['M2']-B.H1c)/.10,abs(A['M3']-B.H1w)/.10,abs(A['M4']-B.sttr)/.02,
         A['ks_D']/.05,abs(A['M6']-B.npmi)/.02,A['M7']/.05,abs(A['M8_delta'])/.05]
    Q={'M1_500':abs(A['slope500']-B.slope500)<0.10,'M7_eq':A['M7_eq']<0.05,'M8_sig':abs(A['M8_sig']-B.sig)<0.05}
    # Einzellauf-Bestehen (Paper 3.4: alle 8 im selben Lauf)
    def lp(r): return [abs(r['slope']-B.slope)<.1 and abs(r['r2']-B.r2)<.05,abs(r['M2']-B.H1c)<.1,abs(r['M3']-B.H1w)<.1,abs(r['M4']-B.sttr)<.02,
                       r['ks_p']>0.05,abs(r['M6']-B.npmi)<.02,r['M7']<.05,r['M8_delta']<.05]
    lauf8=sum(all(lp(r)) for r in runs_metrics)
    return dict(mittel=A,sd=S,pass_={k:bool(v) for k,v in P.items()},n_pass=int(sum(P.values())),D=float(np.mean(sub)),pruef={k:bool(v) for k,v in Q.items()},laeufe_8von8=int(lauf8),n_laeufe=len(runs_metrics))
