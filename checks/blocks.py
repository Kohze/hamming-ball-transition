"""Floating point screening followed by exact certificates for the printed pairs."""
from pathlib import Path
import math, json, os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.stats import binom
if not __debug__: raise SystemExit('Enable assertions.')
out=Path(__file__).resolve().parents[1]/'evidence'
def loss(n,j):
    if j==0:return float(n)
    i=np.arange(max(0,j-300),j,dtype=float)
    return float(eigh_tridiagonal(np.full(len(i)+1,float(n)),-np.sqrt((n-i)*(i+1)),
        select='i',select_range=(0,0),eigvals_only=True)[0])
def volume(n,j):
    s=t=1
    for i in range(1,j+1):
        t=t*(n-i+1)//i
        s+=t
    return s
scale=10**9
def positive(n,j,h):
    a=1; b=n*scale-h
    if b<=0:return False
    for i in range(1,j+1):
        a,b=b,(n*scale-h)*b-scale**2*i*(n-i+1)*a
        if b<0:return False
        assert b>0
    return True
def search(n,j):
    prob=binom.cdf(j,n,.5)
    ms=np.arange(1,n)
    rs=binom.ppf(prob,ms,.5).astype(int)
    rs-=binom.cdf(rs,ms,.5)>prob
    ls=np.full(n-1,np.inf)
    for i in np.flatnonzero(rs>=0):
        ls[i]=loss(ms[i],rs[i])
    i=int(ls.argmin())
    m,r=int(ms[i]),int(rs[i])
    x=loss(n,j);y=float(ls[i])
    print(n,j,m,r,round(x-y,9),flush=True)
    if x-y<1.e-7:return None
    h=round((x+y)*scale/2)
    assert (volume(m,r)<<(n-m))<=volume(n,j)
    assert positive(n,j,h) and not positive(m,r,h)
    return dict(n=n,j=j,m=m,r=r,threshold_numerator=h,denominator=scale,
                estimated_gain=x-y,exact_strict_win=True)
rows=[]
for n in (1000,3000,10000):
    for c in (.7,.9,1,1.05,1.1):
        row=search(n,n//2-round(c*n**(2/3)))
        if row:rows.append(row)
assert len(rows)>=3
(out/'blocks.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
