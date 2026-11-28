"""Recompute five-hour planning scenarios; not a billing prediction."""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((ROOT/'benchmarks/workload.csv').open()))
assert int(rows[0]['circuits'])==4*4*3*3*9*6
assert int(rows[1]['circuits'])==4*4*3*9*3
assert int(rows[2]['circuits'])==4*6*4
for r in rows:assert int(r['executions'])==int(r['circuits'])*int(r['shots_per_circuit'])
n=sum(int(r['executions']) for r in rows[:-1]);assert n==int(rows[-1]['executions'])==37552128
for delay in (350,420,450):
    hours=(120*2+n*delay*1e-6)/3600
    print(f'{delay} us/execution: {hours:.6f} h; remaining within 5h: {5-hours:.6f} h')
