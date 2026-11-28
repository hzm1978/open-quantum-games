"""Numerical cross-check of the exact geometric-discord consequence of fairness."""
from pathlib import Path
import csv
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
DATA=ROOT/'data';DATA.mkdir(exist_ok=True)
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex)
P=[X,Y,Z]
PHI=np.array([1,0,0,1],complex)/np.sqrt(2)
RHO0=np.outer(PHI,PHI.conj())
def kraus(k,a):
 q=(1+k)/2
 return [np.sqrt(q)*np.array([[1,0],[0,np.sqrt(a)]],complex),np.sqrt(q)*np.array([[0,np.sqrt(1-a)],[0,0]],complex),np.sqrt(1-q)*np.array([[np.sqrt(a),0],[0,1]],complex),np.sqrt(1-q)*np.array([[0,0],[np.sqrt(1-a),0]],complex)]
def channel(rho,k,a,side):
 out=np.zeros_like(rho)
 for K in kraus(k,a):
  U=np.kron(K,I) if side==0 else np.kron(I,K)
  out+=U@rho@U.conj().T
 return out
def su2(rng):
 q=rng.normal(size=4);q/=np.linalg.norm(q);w,x,y,z=q
 return np.array([[w-1j*z,-y-1j*x],[y-1j*x,w+1j*z]],complex)
def data(rho):
 A=np.array([np.trace(rho@np.kron(p,I)).real for p in P])
 B=np.array([np.trace(rho@np.kron(I,p)).real for p in P])
 T=np.array([[np.trace(rho@np.kron(p,q)).real for q in P] for p in P])
 return A,B,T
def geometric_discord(x,T):
 K=np.outer(x,x)+T@T.T
 return .25*(np.dot(x,x)+np.sum(T*T)-np.linalg.eigvalsh(K)[-1])
def main():
 rng=np.random.default_rng(20261127);rows=[];errA=errB=errIso=0.
 for _ in range(10000):
  kA,kB=rng.uniform(.01,1,2);kap=kA*kB;gamma=1/(1+kap);a=kap/(1+kap);s=a
  rho=channel(channel(RHO0,kA,a,0),kB,a,1)
  UA=su2(rng);UB=su2(rng);U=np.kron(UA,UB);rho=U@rho@U.conj().T
  x,y,T=data(rho)
  dA=geometric_discord(x,T);dB=geometric_discord(y,T.T)
  target=s*s/2
  errA=max(errA,abs(dA-target));errB=max(errB,abs(dB-target));errIso=max(errIso,np.max(np.abs(T@T.T-s*s*np.eye(3))))
  rows.append(dict(kA=kA,kB=kB,s=s,DG_A=dA,DG_B=dB,target_s2_over2=target,separable=(4*kap*kap+(kA-kB)**2<=1)))
 with (DATA/'discord_fairness_validation.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 print('10000 randomized asymmetric-GAD fair states with independent local SU(2) rotations')
 print('max |D_G^A-s^2/2| =',errA)
 print('max |D_G^B-s^2/2| =',errB)
 print('max isotropy residual =',errIso)
 assert max(errA,errB,errIso)<1e-12
if __name__=='__main__':main()
