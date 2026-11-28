"""Compile-only benchmark for a proposed dissipative Ising chain; no job submission.
Default: explicit native-gate decomposition and ASAP scheduling on archived topology.
--qiskit: optional actual IBM backend-target compilation, requiring saved credentials.
"""
import argparse, csv, json, math
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
PI = math.pi


def circuit(n, steps, gamma=.25, eta=.5, bases='XY'):
    """Alternating system/bath sites; two reset operations per bath per step."""
    if n < 2 or steps < 1 or not 0 <= gamma < 1 or eta < 0:
        raise ValueError('invalid parameters')
    ops = []
    def add(g, *q, angle=None): ops.append((g, q, angle))
    def h(q):
        add('rz', q, angle=PI/2); add('sx', q); add('rz', q, angle=PI/2)
    def cx(a,b): h(b); add('cz', a,b); h(b)
    def swap(a,b): cx(a,b); cx(b,a); cx(a,b)
    def zz(a,b,t): cx(a,b); add('rz',b,angle=t); cx(a,b)
    def xx(a,b,t): h(a); h(b); zz(a,b,t); h(a); h(b)
    def yy(a,b,t):
        for q in (a,b): add('rx',q,angle=PI/2)
        zz(a,b,t)
        for q in (a,b): add('rx',q,angle=-PI/2)
    for i in range(n): h(2*i)
    a = 1-gamma
    theta = math.acos(math.sqrt(a))
    p = (1-a**(eta/2))/2
    for _ in range(steps):
        # Noncommuting local transverse field and nearest-neighbor Ising coupling.
        for i in range(n): add('rx',2*i,angle=.3)
        for parity in (0,1):
            for i in range(parity,n-1,2):
                s,e,t=2*i,2*i+1,2*i+2
                swap(s,e); zz(e,t,.4); swap(s,e)
        # Independent zero-temperature amplitude damping and pure dephasing.
        for i in range(n):
            s,e=2*i,2*i+1
            add('reset',e); xx(s,e,theta); yy(s,e,theta)
            add('reset',e)
            add('rz',e,angle=-PI/2); add('rx',e,angle=2*math.asin(math.sqrt(p))); add('rz',e,angle=PI/2)
            add('cz',s,e)
    for i in range(n):
        s=2*i; b=bases[i%2]
        if b=='X': h(s)
        elif b=='Y': add('rz',s,angle=-PI/2); h(s)
        elif b!='Z': raise ValueError('invalid basis')
        add('measure',s)
    return ops


def metrics(ops, width, durations):
    depth=[0]*width; czdepth=[0]*width; time=[0.]*width; cz=0
    for g,q,_ in ops:
        if g=='cz':
            assert len(q)==2 and abs(q[0]-q[1])==1
            cz+=1
        d=max(depth[i] for i in q)+1
        c=max(czdepth[i] for i in q)+(g=='cz')
        t=max(time[i] for i in q)+durations[g]
        for i in q: depth[i]=d; czdepth[i]=c; time[i]=t
    return dict(cz_count=cz, depth=max(depth), cz_depth=max(czdepth), modeled_us=max(time)/1000)


def qiskit_compile(ops, n, layout, backend):
    from qiskit import QuantumCircuit, transpile
    qc=QuantumCircuit(2*n,n)
    for g,q,t in ops:
        if g=='measure': qc.measure(q[0],q[0]//2)
        elif t is None: getattr(qc,g)(*q)
        else: getattr(qc,g)(t,*q)
    isa=transpile(qc,backend=backend,initial_layout=layout,optimization_level=1,seed_transpiler=42)
    counts=isa.count_ops()
    two=sum(len(x.qubits)==2 and x.operation.name!='barrier' for x in isa.data)
    return dict(two_qubit_gates=two,depth=isa.depth(),two_qubit_depth=isa.depth(lambda x:len(x.qubits)==2 and x.operation.name!='barrier'),operations={str(k):int(v) for k,v in counts.items()})


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--qiskit',action='store_true'); ap.add_argument('--backend',default='ibm_kingston'); ap.add_argument('--out',type=Path,default=None); args=ap.parse_args()
    snap=json.loads((ROOT/'benchmarks/kingston_path.json').read_text()); path=snap['physical_path']; assert len(set(path))==96
    backend=None
    if args.qiskit:
        from qiskit_ibm_runtime import QiskitRuntimeService
        backend=QiskitRuntimeService().backend(args.backend)
        if backend.name!=snap['backend']: raise ValueError('historical layout is Kingston-specific')
    rows=[]
    for n in (4,8,16,32,48):
        for d in (1,2,3):
            ops=circuit(n,d); m=metrics(ops,2*n,snap['max_gate_length_ns_on_path']); assert m['cz_count']==d*(13*n-8)
            row=dict(system_qubits=n,physical_qubits=2*n,steps=d,**m)
            if backend: row.update({f'live_{k}':v for k,v in qiskit_compile(ops,n,path[:2*n],backend).items()})
            rows.append(row)
    out=args.out or ROOT/'benchmarks'/('live_compile.json' if backend else 'offline_compile.csv')
    if backend: out.write_text(json.dumps(dict(backend=backend.name,layout=path,rows=rows),indent=2)+'\n')
    else:
        with out.open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader();w.writerows(rows)
    print(out); print(*rows,sep='\n')

if __name__=='__main__': main()
