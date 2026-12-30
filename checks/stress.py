"""Exhaustive finite stress tests for projections and unions of layers."""
from pathlib import Path
import math, json, os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
import numpy as np
if not __debug__:raise SystemExit("Enable assertions.")
out=Path(__file__).resolve().parents[1]/'evidence'
def project(S,i,j):
    return {x>>i & ((1<<(j-i))-1) for x in S}
def greedy(S,n,k):
    lo=0;product=1
    for i in range(k):
        j=lo+1
        limit=n-(k-1-i)
        if i==k-1:j=n
        while j<limit and (1<<((j-lo)*k))*len(S)<(1<<n)*len(project(S,lo,j))**k:
            j+=1
        r=len(project(S,lo,j))
        assert lo<j<=limit
        # K_i <= K/k + log 2, checked with integer powers.
        assert (1<<((j-lo)*k))*len(S)<=(1<<(n+k))*r**k
        product*=r
        lo=j
    assert lo==n and product>=len(S)
count=0
for mask in range(1,1<<16):
    S=[x for x in range(16) if mask>>x&1]
    for k in (2,3,4):
        greedy(S,4,k)
        count+=1
rng=np.random.default_rng(20261229)
for n in (10,30,50):
    for _ in range(150):
        S=set(map(int,rng.integers(1<<n,size=int(rng.integers(1,160)))))
        greedy(S,n,int(rng.integers(2,n+1)))
runs=unions=0
worst=0.
for n in range(1,14):
    b=[math.comb(n,i) for i in range(n+1)]
    e=np.sqrt(np.arange(1,n+1,dtype=float)*np.arange(n,0,-1))
    J=np.diag(e,1)+np.diag(e,-1)
    lam={}
    for i in range(n+1):
        for j in range(i,n+1):
            top=np.linalg.eigvalsh(J[i:j+1,i:j+1])[-1]
            lam[i,j]=top
            if i+j<=n:
                D=j-i+1
                A=2*max(e[i:j],default=0)
                assert top<=A*math.cos(math.pi/(D+1))+1.e-10
                assert sum(b[:i])*(n-j+1)**D<=sum(b[:j+1])*j**D
                runs+=1
    for mask in range(1,1<<(n+1)):
        indices=[i for i in range(n+1) if mask>>i&1]
        top=np.linalg.eigvalsh(J[np.ix_(indices,indices)])[-1]
        lo=indices[0];prev=lo
        best=0
        for i in indices[1:]:
            if i!=prev+1:
                best=max(best,lam[lo,prev])
                lo=i
            prev=i
        best=max(best,lam[lo,prev])
        worst=max(worst,abs(top-best))
        unions+=1
assert worst<1.e-10
data=dict(exhaustive_cuts=count,random_cuts=450,layer_unions=unions,
          run_inequalities=runs,max_discrepancy=float(worst))
print(data)
(out/'stress.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
