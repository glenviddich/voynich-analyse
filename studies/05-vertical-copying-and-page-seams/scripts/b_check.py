import sys; sys.argv=['x']
exec(open('b_naht.py').read().split('# ---------- B1 ----------')[0].replace("sys.exit()","pass"))
exec(open('b_naht.py').read().split('# ---------- B1 ----------')[1].split("print('\\n## B1")[0])
for nm in ('h3 innen Lv->Rr','h1 recto->verso','h2 Lesefolge verso->nächstes'):
    pp=[(x,y) for x,y in H[nm] if units[x]['H']=='3' and units[y]['H']=='3']
    for x,y in pp:
        pool=[z for z in U if z!=x and z!=y and units[z]['H']=='3' and units[z]['Q']==units[x]['Q']]
        s=S(END[x],BEG[y]); f=[S(END[x],BEG[z]) for z in pool]
        print(nm,x,y,units[x]['Q'],f'S={s:.4f} AUC={auc(s,f):.2f} pool={len(pool)} poolmean={np.nanmean(f):.4f}')
