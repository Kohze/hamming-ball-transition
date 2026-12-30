"""Fine correction at a^3/sqrt(N)=12, using a Stirling expansion on the volume side."""
import os, math, json
from pathlib import Path
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import ai_zeros
if not __debug__: raise SystemExit('Enable assertions.')
out=Path(__file__).resolve().parents[1]/'evidence'
C=-ai_zeros(1)[0][0]*2**(1/3)
def one(a):
    N=(a**3/12)**2
    M=math.ceil(14*math.sqrt(N)/a**(1/3))
    d=a/math.sqrt(N)
    k=np.arange(1,M+1,dtype=float)
    t=d+2*k/N
    s=t[:-1]+1/N
    b=np.sqrt(1+2/N+1/N**2-s*s)
    eig,f=eigh_tridiagonal(np.full(M,N),-N*b/2,select='i',
                           select_range=(0,0),lapack_driver='stebz')
    f=f[:,0]; prod=f[1:]*f[:-1]
    P=lambda x:N*x*(x-d/2)-1
    v=P(t)@(f*f)+(M+1)*((N+1)**2-(N*t[-1]+1)**2)/(4*N)*f[-1]**2
    E=2*v/(1+math.sqrt(1-2*v/N))
    assert abs(E-eig[0])<1e-9*N
    Ea=math.sqrt(N)*((s/b)@prod)
    # First remove the cancellation between E and the virial contribution.
    Edot=(1.5*E*E/N-E**3/(2*N**2)+(1-E/N)*(1/N+v-P(t)@(f*f))
        - (P(s)*(s*s-2/N-1/N**2)/b)@prod+(1/b)@prod/N)
    arr=np.ones(M)
    arr[1:]=np.cumprod((1-t[:-1])/(1+t[1:]))
    arr/=arr.sum()
    I=t*t*(.5+t*t*(1/12+t*t*(1/30+t*t*(1/56+t*t*(1/90+t*t/132)))))
    g=np.arctanh(t)
    h=1-t*t
    rem=(1-4/h)/(12*N)
    td=-t+d/2
    negDot=arr@(-.5+N*(-td*g-I)+td*t/h-rem-8*t*td/(12*N*h*h))
    Ka=arr@(N*g-t/h+8*t/(12*N*h*h))/math.sqrt(N)
    res=a**(10/3)*(Edot+Ea/Ka*negDot)
    return dict(a=a,N=N,M=M,scaled=res,limit=-12*C,ratio=res/(-12*C))
rows=[one(a) for a in (12,24,48,96,144)]
for row in rows:print(row)
assert abs(rows[-1]['ratio']-1)<.1
(out/'fine.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
