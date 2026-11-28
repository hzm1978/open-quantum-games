"""Reproduce two preliminary hardware point estimates from sanitized counts."""
import csv
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
P=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
PAR=np.array([1,-1,-1,1]); SA=np.array([1,-1,1,-1]); SB=np.array([1,1,-1,-1])
WEIGHTS=np.array([[3,2,2,2,2],[3,2,0,4,2]])/11

def load(name):
    rows=list(csv.DictReader((ROOT/'data'/f'{name}_counts.csv').open()))
    r={(int(x['case']),int(x['setting']),int(x['branch'])):np.array([int(x[f'n{i}']) for i in range(4)]) for x in rows}
    assert len(r)==len(rows)==89
    assert all(sum(x)==(2048 if name=='dephasing' else 3072) for x in r.values())
    q={k:v/v.sum() for k,v in r.items()}
    M=np.array([(q[-1,j,-1]+q[-2,j,-1])/2 for j in range(4)]).T
    assert np.linalg.cond(M)<10
    return q,M

def density(pc):
    t=(pc@PAR).reshape(3,3); a=(pc@SA).reshape(3,3).mean(1); b=(pc@SB).reshape(3,3).mean(0)
    rho=np.eye(4,dtype=complex)
    for i in range(3):
        rho+=a[i]*np.kron(P[i+1],P[0])+b[i]*np.kron(P[0],P[i+1])
        for j in range(3):rho+=t[i,j]*np.kron(P[i+1],P[j+1])
    return rho/4,t

def main():
    q,M=load('dephasing'); gaps=[]
    for c in range(9):
        pc=np.linalg.solve(M,np.array([q[c,j,-1] for j in range(9)]).T).T
        _,t=density(pc);gaps.append(t[2,2]-(t[0,0]-t[1,1])/2)
    delta=gaps[7]-gaps[1];print('dephasing gaps',gaps,'contrast',delta)
    assert abs(delta-.20617939681105077)<1e-12
    q,M=load('equal_tensor');ts=[];ls=[]
    for c in range(2):
        pc=np.linalg.solve(M,np.array([sum(WEIGHTS[c,k]*q[c,j,k] for k in range(5) if WEIGHTS[c,k]) for j in range(9)]).T).T
        rho,t=density(pc);ts.append(t);ls.append(np.linalg.eigvalsh(rho.reshape(2,2,2,2).swapaxes(1,3).reshape(4,4))[0])
    dt=ts[0]-ts[1];upper=max(np.linalg.norm(dt)/3,np.linalg.norm(dt[:,2])/2,np.linalg.norm(dt[2,:])/2)
    print('linear PPT',ls,'cross-state W1 point upper',upper)
    assert np.allclose(ls,[.04734652799311014,-.04046076941639169],atol=1e-12,rtol=0)

if __name__=='__main__':main()
