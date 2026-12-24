import numpy as np,math
from fractions import Fraction
from collections import defaultdict
def sieve(n):
 s=np.ones(n+1,dtype=bool)
 s[:2]=False
 for p in range(2,math.isqrt(n)+1):
  if s[p]:s[p*p::p]=False
 return np.flatnonzero(s)
pp=sieve(10**6)[2:]
p=pp.astype(float)
const=9*np.exp(np.sum(np.log1p(-3/p)-3*np.log1p(-1/p)))
def factor(d):
 fac=Fraction(1)
 for q in pp[pp<=d]:
  if d%q==0:fac*=Fraction(int(q-2),int(q-3))
 return fac
q,w=np.polynomial.legendre.leggauss(48)
def hl(a,b,si):
 start,end=(10**9+b,2*10**9+a) if si==0 else (10**9,2*10**9)
 sign=1 if si==1 else -1
 x=(end+start)/2+(end-start)*q/2
 return const*(end-start)/2*sum(w/(np.log(x)*np.log(x+sign*a)*np.log(x+sign*b)))*float(factor(b-a))
