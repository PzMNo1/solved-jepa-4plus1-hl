# Results

These are simulation results on the community MuJoCo reconstruction only. They
are not results from Jiayi Weng's official evaluator; no runnable official
package was found in the checked author-linked sources.

The checked controller is the frozen `v3/sim/policy.py`, a pure-state
controller of 1,463 bytes. Runs used Python 3.12.3, NumPy 2.6.0 and MuJoCo
4.2.0 with EGL software rendering and at most four workers. Every batch
reported zero solver warnings.

| Split | Seeds | Trials | Result |
| --- | --- | ---: | --- |
| Development | 10000–10099 | 500 (100 per task) | 500/500 |
| Frozen test | 21000–21099 | 500 (100 per task) | 500/500 |
| Fresh normal | 91000–91099 | 500 (100 per task) | 500/500 |
| Fresh wide (`--wide`) | 92000–92099 | 500 (100 per task) | 500/500 |

Each split passed 100/100 in all five tasks: `jepa_arrange`, `jepa_perturb`,
`marker_insert`, `airpods_insert` and `rubiks_turn`. The raw per-trial output
of the two fresh splits is in `state_91000-91099.json` and
`state_wide_92000-92099.json`.

`--wide` doubles the movable-object initial x/y ranges. The task definitions,
scoring thresholds, episode budgets, settling checks and zero-solver-warning
requirement are unchanged.

The evaluator reported the following for the two runs with checked-in raw
results:

```json
{"mujoco": "4.2.0", "numpy": "2.6.0", "trials": 100, "word": "JEPA",
 "policy_bytes": 1463, "timestep": 0.002, "settle_seconds": 0.35}
```
