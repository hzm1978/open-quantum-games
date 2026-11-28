# Offline compilation benchmark

kingston_path.json is a minimal topology/timing extract from the historical 2026-11-27 Kingston calibration snapshot in the dephasing experiment archive. It records a screened 96-qubit path, the source snapshot SHA-256 and conservative per-gate duration inputs. Every neighboring path edge was checked in both directions. Archived error values are not a prediction of present-day performance.

offline_compile.csv reports counts after explicit decomposition into RX, RZ, SX, CZ, reset and measure, with SWAP routing. Depth is a dependency-based ASAP count; CZ depth counts two-qubit layers, and modeled_us uses maximum archived gate lengths for a simplified dependency timing calculation. This is NOT an IBM backend-target transpilation or a billing/scheduling result. Readout multiplexing, controller/reset scheduling constraints, crosstalk and optimization effects are not modeled. The 8-physical-qubit row is an extra offline example, not included in the proposed main workload.

Run python code/manybody_compile.py from the repository root to regenerate the CSV. Run python code/validate_manybody.py to verify the decomposition against an independent Kraus model for 54 cases (2 and 3 system qubits). The observed maximum density-matrix element discrepancy was 4.030353892027068e-14. For live target compilation use --qiskit; the script only transpiles and writes live_compile.json. The historical layout is Kingston-specific and may need replacement after current calibration review. No circuit is submitted.

The proposed workload in workload.csv is independent of the offline timing column. At 37,552,128 executions and 120 assumed sub-jobs, 2 s per sub-job plus 350 us/execution gives 3.717568 h. At 420 and 450 us/execution the estimates are 4.447748 h and 4.760683 h. These scenarios are not upper confidence bounds. The 5 h ceiling includes contingency and is subject to actual billing, calibration and hardware quality.

## Additional checks
The offline table uses gamma = 0.25, eta = 0.5 and the representative alternating XY readout basis. The explicit CZ count does not vary with these angles or final product measurement bases; actual optimized compilation can depend on them. The planned parameter grid is gamma = 0, 0.25, 0.5, 0.75 and eta = 0, 0.5, 1. The additional circuits are a separate repeat allocation for one-step controls, not a validated error-mitigation overhead estimate.

Run `python code/estimate_workload.py` to recompute the workload scenarios. An authorized holder of the original private archive can independently check the topology with `python code/verify_archived_topology.py /path/to/dephasing_v1_results.zip`. Both were run successfully. See [validation results](validation.json).
