# Open Quantum Games

Research project by Zhiming Huang, School of Economics and Management, Wuyi University.

## Research scope
We investigate conditional expected-payoff distributions in randomized quantum matching pennies under local quantum channels. For independent Haar local directions, equality of the QQ, QC and CQ payoff laws is equivalent to equal singular values of the two-qubit correlation tensor. The project studies relaxation-induced restoration, local polarization, pure dephasing, and the distinction between distributional fairness and entanglement.

## Preliminary hardware evidence
The archived experiments on IBM Fez and Kingston comprise 22 jobs, 1,996 circuits and 1,949,440 measurement shots. The largest completed circuit used six physical qubits (two system qubits and four ancillas); the six-qubit dephasing tomography circuits had 17 transpiled two-qubit gates and maximum depth 38. See [hardware summary](data/hardware_summary.csv).

Two complete sets of four-outcome counts (89 circuits each), with private job metadata removed, are included in [data](data/README.md). The point-estimate reproduction program verifies the dephasing contrast (0.2061794), opposite PPT eigenvalue signs (0.0473465 and -0.0404608), and a cross-state Wasserstein point upper bound (0.0095025). The archived approximate jointly adjusted upper bound is 0.0286771, below the prespecified 0.05 tolerance; conservative finite-sample certification was inconclusive. Later payoff distributions were inferred from tomography. These findings do not certify exact equality on hardware or exclude systematic errors.

## Proposed many-body extension and resource benchmark
A digital dissipative transverse-field Ising chain uses alternating system and resettable environment qubits. The main milestone is 32 system / 64 physical qubits; 48 system / 96 physical qubits is a conditional stretch goal. A 96-node path with 95 bidirectional CZ links was verified against an archived Kingston calibration snapshot, filtering out links with archived error >= 0.02 and nodes with readout error >= 0.10. The archived path is not a current backend target.

The [offline compilation benchmark](benchmarks/offline_compile.csv) uses explicit CZ/native-single-qubit decompositions and a dependency schedule on that path, including SWAP routing. For 96 physical qubits it gives 616/1232/1848 CZ gates at 1/2/3 steps and CZ depths 18/33/48. The 54 small-system density-matrix checks agree with an independent Kraus-channel reference to 4.04e-14. A subsequent compile-only run by the researcher using the IBM Kingston backend target succeeded for all 15 representative circuits (8, 16, 32, 64 and 96 physical qubits; one to three digital steps). See [backend-target compilation results](benchmarks/live_compile_kingston.json). The transpiled CZ counts match the offline counts exactly; at 96 physical qubits the total depths are 88/161/234 and two-qubit depths 18/33/48. This establishes compilation feasibility for the tested circuits, not execution fidelity, current calibration quality, actual QPU usage, or full-grid compilation. No many-body hardware job has been submitted.

The [research proposal](research_proposal.md) and [workload model](benchmarks/workload.csv) support a five-hour request: 37,552,128 planned executions, about 3.72 hours at IBM's baseline estimate and 4.76 hours in a conservative sensitivity scenario. No quantum advantage is assumed.

## Reproduce locally (no QPU use)

    python -m pip install -r requirements.txt
    python code/reproduce_preliminary.py
    python code/discord_fairness_check.py
    python code/manybody_compile.py
    python code/validate_manybody.py

For actual backend-target compilation only, with an existing IBM account:

    python -m pip install qiskit qiskit-ibm-runtime
    python code/manybody_compile.py --qiskit --backend ibm_kingston

The compile script has no job submission path. See [benchmark notes](benchmarks/README.md). The full private research archive and manuscript are not included; the selected public files are sufficient to reproduce these point estimates and offline benchmarks. Manuscript in preparation; no publication, IBM endorsement or quantum speedup is claimed.
