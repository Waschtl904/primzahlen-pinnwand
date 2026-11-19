#!/usr/bin/env python3
"""Profile calculations only: no prime sums. Smooth Phi supported in (1,2)."""
import numpy as np
import json,math,time,pathlib
from scipy.special import roots_legendre
from sympy import mobius,totient

ROOT=pathlib.Path(__file__).parent
US=[0.125,0.25,0.5,1.,2.,4.,8.,16.]
MAXA=64
mus={a:int(mobius(a)) for a in range(1,MAXA+1,2)}

def quadrature(nq):
 z,w=roots_legendre(nq)
 t=1.5+.5*z
 wt=w*.5*np.exp(-1/(1-z*z))
 return t,wt

def phi_transform(xi,t,wt):
 result=np.empty(len(xi))
 for i in range(0,len(xi),256):
  phase=2*np.pi*xi[i:i+256,None]*t[None,:]
  result[i:i+256]=(np.cos(phase)+np.sin(phase))@wt
 return result

def original(u,t,wt,xi_max):
 I=float(wt.sum()); results={}; total=0.; mob=0.
 for a in range(1,MAXA+1,2):
  mu=mus[a]
  if mu:
   m=np.arange(1,int(a*np.sqrt(2*u*xi_max))+1,dtype=float)
   xi=m*m/(2*a*a*u)
   fourier=phi_transform(xi,t,wt)
   sign=np.where(m.astype(int)%2,-1.,1.)
   total+=.5*mu/(a*a)*np.dot(sign,fourier)
   mob+=mu/(a*a)
  if a in (15,31,63,127):
   # Separate known constant tail -I/4 sum mu(a)/a²; all remaining tail is oscillatory.
   # This accelerated value is an auxiliary check, not an independent proof of the theta identity.
   corrected=total-I/4*(8/(np.pi*np.pi)-mob)
   results[str(a)]={'raw':float(total),'constant_tail_corrected':float(corrected),'constant_correction':float(corrected-total)}
 return results

def transformed(u,t,wt,xi_max):
 I=float(wt.sum())
 # Phase j²u/(8t); cap its maximum frequency over 1<t<2.
 maxj=int(np.sqrt(8*xi_max/u))
 j=np.arange(1,maxj+1,2,dtype=float)
 phij=np.array([int(totient(int(n))) for n in j],dtype=float)
 phase=np.pi*j[:,None]**2*u/(4*t[None,:])
 cos_int=np.cos(phase)@(wt/np.sqrt(t))
 sin_int=np.sin(phase)@(wt*np.sqrt(t))
 G=np.pi/np.sqrt(2*u)/I*np.dot(phij/j**3,sin_int)
 L=-2*I/np.pi**2+np.sqrt(u/2)*np.dot(phij/j,cos_int)
 # Differentiate the smooth, averaged G series analytically; no numerical derivative here.
 Gu=-G/(2*u)+np.pi/np.sqrt(2*u)/I*np.dot(phij/j**3, 
          (np.cos(phase)@(wt/np.sqrt(t)))*(np.pi*j*j/4))
 fromG=4*I/np.pi**2*(-.5+.5*G+u*Gu)
 return {'G':float(G),'B_G':float(G-1),'L':float(L),'L_from_G_derivative':float(fromG),'j_cutoff':maxj,'I':I}

def run(nq,xi):
 t,wt=quadrature(nq)
 data=[]
 for u in US:
  tr=transformed(u,t,wt,xi)
  orig=original(u,t,wt,xi)
  data.append({'u':u,'transformed':tr,'LOP_original':orig,
    'difference_corrected63_minus_transformed':orig['63']['constant_tail_corrected']-tr['L'],
    'difference_raw63_minus_transformed':orig['63']['raw']-tr['L']})
 return {'quadrature_nodes':nq,'frequency_cutoff':xi,'max_a':63,'data':data}

if __name__=='__main__':
 start=time.perf_counter()
 runs=[run(512,80),run(1024,160),run(2048,320)]
 MAXA=128
 mus={a:int(mobius(a)) for a in range(1,MAXA+1,2)}
 tt,ww=quadrature(2048)
 small_original=original(0.125,tt,ww,320)
 small_transformed=transformed(0.125,tt,ww,320)
 result={'phi':'exp(-1/(1-4*(t-1.5)**2)) for 1<t<2, zero otherwise',
  'purpose':'Numerical diagnostic only; no prime sums and no proof from finite precision.',
  'runs':runs,
  'small_u_outer_tail_refinement':{'u':0.125,'LOP_original':small_original,'transformed':small_transformed},
  'elapsed_seconds':time.perf_counter()-start}
 (ROOT/'comparison.json').write_text(json.dumps(result,indent=2))
 for row in runs[-1]['data']:
  print(row['u'],row['transformed']['G'],row['transformed']['L'],row['difference_raw63_minus_transformed'],row['difference_corrected63_minus_transformed'])
 print('seconds',result['elapsed_seconds'])
