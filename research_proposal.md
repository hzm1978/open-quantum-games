# Scalable quantum games and correlation dynamics in open quantum systems

## Objectives and prior work
The completed two-system-qubit experiments establish a proof of concept for studying payoff laws with correlation tensors and local relaxation/dephasing. The proposed extension will investigate interacting dissipative registers, not simply replicate independent Bell pairs. We will determine how two-body correlation geometry and local payoff statistics change with system size, coupling, damping and dephasing. Global multipartite payoff equivalence is a distinct research question; the two-qubit theorem is not assumed to generalize automatically.

## Model and algorithm
Use an open chain of N system qubits initialized in |+>^N. A digital step applies a transverse-field RX rotation (0.3 radians), nearest-neighbor RZZ couplings (0.4 radians), zero-temperature amplitude damping with parameter gamma, and independent phase damping with coherence multiplier (1-gamma)^(eta/2) per system qubit. This is a discrete channel model; a continuous-time Lindblad limit requires a separate step-size analysis. The first prototype uses one resettable environment qubit per system site. Bath reset before amplitude damping and phase damping permits reuse without adding ancillas per step. No claim of a finite-temperature many-body implementation is made yet.

The alternating system/environment path embeds the circuit using explicit SWAPs and CZ gates. For this concrete decomposition the number of CZ gates is d[8(N-1)+5N] = d(13N-8) at d digital steps; width is 2N. Edge coloring and parallel local channels give bounded logical depth per step on the chosen chain, subject to hardware scheduling. For all nearest-neighbor 3x3 Pauli tensors, nine product-basis settings (ordered basis pairs assigned to alternating sites) suffice, with the order reversed on alternating bonds. Estimate local means and pair correlations from the same bitstrings. Full-state tomography is unnecessary for these selected observables; this does not reconstruct a general many-body state or distribution.

## Milestones and scientific tests
1. 8 and 16 system qubits: verify local channel, interaction and tensor estimators, compare with exact methods where feasible and matrix-product/tensor-network references where appropriate.
2. 32 system / 64 physical qubits: main milestone, validate current backend layout and compile, test correlation-dependent payoff statistics and effects of dissipation for one digital step before increasing depth.
3. 48 system / 96 physical qubits: conditional stretch goal after precision, reset performance and gate-error tests at smaller scales. A connected historical layout and decomposition exist, but hardware fidelity and current backend availability are unverified.
4. Repeat measurements across calibration periods, report statistical intervals, residual anisotropy, systematic-error sensitivity, classical comparison error, transpiled gate counts/depth and billed QPU time. Use staged go/no-go criteria: if readout-corrected observables do not distinguish prespecified control contrasts or compilation shows unacceptable overhead, prioritize smaller or shallower circuits. No post hoc assertion of exact equality or quantum advantage.
5. Release reproducible research software and documented data; prepare a peer-reviewed manuscript.

## Five-hour workload
Four N values (8, 16, 32, 48) x four damping values x three dephasing values x three digital depths x nine measurement settings x six independent repeats = 7776 main circuits. An additional 1296 circuits cover selected one-step controls (all four sizes, four damping and three dephasing conditions, nine settings, three repeats). Four local-readout calibration circuits (all-zero and all-one preparation before/after each size/repeat block) give 96 calibration circuits. These calibrations estimate marginal assignment errors; correlated readout requires separate diagnostics. With 4096 shots each the total is 37,552,128 circuit executions.

IBM's baseline 0.00035 s/execution plus 2 s per sub-job gives 3.72 h assuming 120 sub-jobs. A sensitivity scenario of 0.00045 s/execution gives 4.76 h under the same overhead assumption. The five-hour request is a planning ceiling, not a measured cost or guarantee. Split the work into stages and track actual usage, reducing depth, repeats, or omitting the stretch goal if necessary. Large-scale advanced mitigation or extra correlated-readout calibration is not included in the baseline.

References:
- IBM Quantum Credits: https://www.ibm.com/quantum/quantum-credits
- IBM workload usage estimate: https://quantum.cloud.ibm.com/docs/en/ibm-quantum-compute/estimate-job-run-time

## Current status
The completed hardware proof of concept used at most six physical qubits and 17 two-qubit gates per six-qubit dephasing tomography circuit. The new many-body study is at the offline compilation and small-system simulation stage. Actual current-backend transpilation and all many-body QPU execution remain pending. No new QPU usage was incurred for this benchmark.
