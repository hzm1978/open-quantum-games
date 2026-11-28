"""Small-system density-matrix check against an independent channel model."""
import numpy as np
from manybody_compile import circuit
I=np.eye(2,dtype=complex); X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]],complex); Z=np.diag([1,-1]).astype(complex)
H=(X+Z)/np.sqrt(2); CZ=np.diag([1,1,1,-1]); SX=(I-1j*X)/np.sqrt(2)
def rot(p,t):return np.cos(t/2)*I-1j*np.sin(t/2)*p
def apply(rho,u,qs,n):
    # Apply U to ordered tensor factors (q0 is most significant here).
    rest=[i for i in range(n) if i not in qs]; order=list(qs)+rest; axes=order+[i+n for i in order]
    k=2**len(qs); r=2**len(rest)
    t=rho.reshape([2]*(2*n)).transpose(axes).reshape(k,r,k,r)
    t=np.einsum('ai,irjs,bj->arbs',u,t,u.conj(),optimize=True)
    return t.reshape([2]*(2*n)).transpose(np.argsort(axes)).reshape(rho.shape)
def initial(n):
    rho=np.zeros((2**n,2**n),complex);rho[0,0]=1;return rho
def compiled(n,d,g,e):
    rho=initial(2*n)
    for name,qs,t in circuit(n,d,g,e,'ZZ'):
        if name=='measure':continue
        if name=='reset':
            rho=sum(apply(rho,k,qs,2*n) for k in (np.diag([1,0]),np.array([[0,1],[0,0]])))
        else:
            u={'sx':SX,'cz':CZ}.get(name)
            if name=='rx':u=rot(X,t)
            if name=='rz':u=rot(Z,t)
            rho=apply(rho,u,qs,2*n)
    a=list(range(0,2*n,2));b=list(range(1,2*n,2));axes=a+b+[i+2*n for i in a+b];k=2**n
    return np.trace(rho.reshape([2]*(4*n)).transpose(axes).reshape(k,k,k,k),axis1=1,axis2=3)
def reference(n,d,g,e):
    rho=initial(n)
    for i in range(n):rho=apply(rho,H,[i],n)
    a=1-g;p=(1-a**(e/2))/2
    k0=np.diag([1,np.sqrt(a)]);k1=np.array([[0,np.sqrt(g)],[0,0]])
    for _ in range(d):
        for i in range(n):rho=apply(rho,rot(X,.3),[i],n)
        for i in range(n-1):rho=apply(rho,np.diag(np.exp(-.2j*np.array([1,-1,-1,1]))),[i,i+1],n)
        for i in range(n):
            rho=apply(rho,k0,[i],n)+apply(rho,k1,[i],n)
            rho=(1-p)*rho+p*apply(rho,Z,[i],n)
    return rho
if __name__=='__main__':
    errs=[]
    for n in (2,3):
        for d in (1,2,3):
            for g in (0.,.25,.75):
                for e in (0.,.5,1.):
                    errs.append(float(np.max(np.abs(compiled(n,d,g,e)-reference(n,d,g,e)))))
    print('cases',len(errs),'max_abs_density_error',max(errs)); assert max(errs)<1e-11
