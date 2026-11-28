"""Verify the public topology extract against the original private ZIP or JSON."""
import argparse, hashlib, json, zipfile, statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('archive',type=Path); args=parser.parse_args()
    if args.archive.suffix.lower()=='.zip':
        with zipfile.ZipFile(args.archive) as z:
            names=[n for n in z.namelist() if n.replace('\\','/').split('/')[-1]=='calibration_snapshot.json']
            assert len(names)==1; raw=z.read(names[0])
    else:raw=args.archive.read_bytes()
    snap=json.loads((ROOT/'benchmarks/kingston_path.json').read_text()); d=json.loads(raw)
    assert hashlib.sha256(raw).hexdigest()==snap['snapshot_sha256']
    assert d['backend_name']==snap['backend'] and d['last_update_date']==snap['snapshot_date']
    p=snap['physical_path'];assert len(p)==len(set(p))==96
    G={(g['gate'],tuple(g['qubits'])):{v['name']:v for v in g['parameters']} for g in d['gates']}
    edges=list(zip(p,p[1:]));assert len(edges)==snap['bidirectional_cz_edges_verified']==95
    for a,b in edges:
        for edge in ((a,b),(b,a)):assert G['cz',edge]['gate_error']['value']<.02
    qe=[next(v['value'] for v in d['qubits'][q] if v['name']=='readout_error') for q in p]
    assert max(qe)<.10 and max(qe)==snap['max_readout_error_on_path']
    err=[G['cz',e]['gate_error']['value'] for e in edges]
    assert [min(err),statistics.median(err),max(err)]==snap['cz_error_min_median_max']
    for gate,value in snap['max_gate_length_ns_on_path'].items():
        keys=edges if gate=='cz' else [(q,) for q in p]
        assert all(G[gate,e]['gate_length']['unit']=='ns' for e in keys)
        assert max(G[gate,e]['gate_length']['value'] for e in keys)==value
    print('PASS: snapshot SHA-256, 96 unique sites, 95 bidirectional CZ links, archived error filters and duration values.')
if __name__=='__main__':main()
