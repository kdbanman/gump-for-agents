#!/usr/bin/env python3
"""How ordinary the death-path states look before the boom: mean z-scores of the populations (now, and the deterministic
look-aheads) against the states k >= 20 of the same paths.   python3 research/blast/ffsw/qhidden.py NPZ [NPZ ...] (from qfeat.py)"""
import numpy as np, sys
for path in sys.argv[1:]:
    z=np.load(path); feat,lq,k,d,A=z['feat'],z['lq'],z['k'],z['d'],int(z['A']); names=list(z['names'])
    nd=d.max()+1; KB=k.max()+1
    F=np.full((nd,KB,feat.shape[1]),np.nan); F[d,k]=feat; Q=np.full((nd,KB),np.nan); Q[d,k]=lq
    pop=F[:,:,0]; kb=np.nanargmax(pop[:,1:31],1)+1
    base=F[:,20:,:].reshape(-1,feat.shape[1]); mu=np.nanmean(base,0); sd=np.nanstd(base,0)
    print(path, 'A',A, 'baseline (k>=20) mean/sd:', ' '.join(f'{n}={m:.1f}/{s:.1f}' for n,m,s in zip(names[:9],mu[:9],sd[:9])))
    print('  j   median lnq  ' + '  '.join(f'{n:>6s}' for n in names[:9]) + '   (mean z-score against the baseline)')
    for j in range(5,-2,-1):
        rows=[(i,kb[i]+j) for i in range(nd) if 1<=kb[i]+j<KB]
        X=np.array([F[i,kk,:9] for i,kk in rows]); l=np.array([Q[i,kk] for i,kk in rows])
        zz=(X-mu[:9])/sd[:9]
        print(f' {j:+d}   {np.median(l):7.2f}   '+'  '.join(f'{v:+6.2f}' for v in zz.mean(0)))
