"""Follow-up 1 (Dec 2026): the paper's KS acceptance rule for M2 (H1char) and M3 (H1word), made computable.
Paper 3.2: "Kolmogorov-Smirnov test on 30 per-run values vs. the Voynich value, p > 0.05". The code instead uses
|mean - Voynich| < 0.10. Three readings:
  V0 literal   one-sample KS of the 30 run values against a point mass at the Voynich value. The empirical CDF must
               jump from 0 to 1 at one point, so D >= 0.5 for ANY sample of distinct values -> p < 1e-6 at n = 30:
               every model fails, whatever it does. Not a usable test.
  V1 run range Voynich value inside the spread of the runs: two-sided empirical p = 2*min(share <= v, share >= v)
               (with ties counted on both sides), pass if p > 0.05. Strict: run-to-run SD is tiny (~0.003 bit).
  V2 block KS  both texts cut into 10 contiguous blocks of equal size; M2/M3 per block; two-sample KS Voynich blocks
               (10) vs model blocks (10 per run, pooled); pass if p > 0.05. Length-matched (conditional entropies
               depend on sample size) and it compares the level AND the within-text variation, which is the
               only sense in which a distribution test on these entropies means something."""
import numpy as np
from scipy import stats
import ou_metriken as om
NB=10
def blocks(words,nb=NB):
    s=len(words)//nb; return [words[i*s:(i+1)*s] for i in range(nb)]
def block_values(words):
    bl=blocks(words); return [om.conditional_entropy(list(' '.join(b))) for b in bl],[om.conditional_entropy(b) for b in bl]
def v0(vals,v):
    r=stats.kstest(np.asarray(vals,float),lambda x:(np.asarray(x)>=v).astype(float)); return float(r.statistic),float(r.pvalue)
def v1(vals,v):
    a=np.asarray(vals,float); p=2*min(np.mean(a<=v),np.mean(a>=v)); return float(min(p,1.0))
def v2(model_blocks,voy_blocks):
    r=stats.ks_2samp(voy_blocks,model_blocks); return float(r.statistic),float(r.pvalue)
def evaluate(run_vals_M2,run_vals_M3,blk_M2,blk_M3,B,voyblk):
    """run_vals_*: per-run full-text values; blk_*: pooled block values of the model; B: om.Basis; voyblk: (M2 blocks, M3 blocks) of Voynich"""
    o={}
    for k,rv,bv,v,vb in (('M2',run_vals_M2,blk_M2,B.H1c,voyblk[0]),('M3',run_vals_M3,blk_M3,B.H1w,voyblk[1])):
        d0,p0=v0(rv,v); p1=v1(rv,v); d2,p2=v2(bv,vb)
        o[k]=dict(code_pass=bool(abs(np.mean(rv)-v)<0.10),mean=float(np.mean(rv)),sd=float(np.std(rv)),voynich=float(v),
                  V0_D=d0,V0_p=p0,V0_pass=bool(p0>0.05),V1_p=p1,V1_pass=bool(p1>0.05),V2_D=d2,V2_p=p2,V2_pass=bool(p2>0.05),
                  blk_mean=float(np.mean(bv)),blk_sd=float(np.std(bv)),voy_blk_mean=float(np.mean(vb)),voy_blk_sd=float(np.std(vb)))
    return o
