# Open Quantum Games

Research project by Zhiming Huang, School of Economics and Management, Wuyi University.

## Research focus

We study conditional expected-payoff distributions in randomized quantum matching pennies under local quantum channels. For independent Haar-distributed local directions, equality of the QQ, QC and CQ payoff laws is equivalent to equal singular values of the two-qubit correlation tensor. The project investigates relaxation-induced restoration, the role of local polarization, the effects of additional pure dephasing, and the distinction between payoff-distribution fairness and entanglement.

## Completed preliminary work

Experiments on IBM Fez and Kingston used up to six physical qubits (two system qubits and four ancillary qubits). The archived experiments comprise 22 jobs, 1,996 circuits and 1,949,440 measurement shots. The largest reported transpiled two-qubit gate count in the six-qubit dephasing experiment was 17 per tomography circuit (maximum depth 38). These figures describe the two-system-qubit proof of concept, not a large-scale algorithm.

- Generalized amplitude damping: theoretical recovery point and hardware evidence of reduced payoff-distribution distances.
- Additional pure dephasing: prespecified contrast in longitudinal versus transverse correlations, with a positive approximate bootstrap interval.
- Equal ideal correlation tensors: independent mixed-state preparations with opposite PPT signs and approximate cross-state payoff-distribution equivalence under a prespecified tolerance. Conservative finite-sample joint certification was inconclusive.

Later payoff distributions were inferred from tomography rather than directly sampled over all Haar strategies. Statistical intervals are conditional on the stated measurement model and do not exclude systematic hardware errors. See the preliminary results table in this repository.

## Proposed extension

Investigate interacting open-system registers of 8, 16 and 32 system qubits, with 48 system qubits as a stretch goal. The working resource model is up to one reusable environment ancilla per system qubit, yielding a target of 64 physical qubits and a conditional stretch target of 96. These are proposals, not completed benchmarks. See [research proposal](research_proposal.md).

## Reproducibility

This initial public repository is a selected research record, not the complete private experimental archive. The numerical cross-check in `code/discord_fairness_check.py` uses NumPy and does not submit jobs or require IBM credentials. Run it from the repository root after installing the requirements:

```bash
python -m pip install -r requirements.txt
python code/discord_fairness_check.py
```

The script writes a numerical validation CSV. The experiment summary in `data/` records completed hardware work separately from future goals. The manuscript is in preparation; no publication or quantum speedup is claimed.

Full research materials can be requested from the author. No credentials or private author records are included.
