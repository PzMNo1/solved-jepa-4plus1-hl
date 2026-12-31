# Solved-JEPA 4+1: pure-state heuristic controller

> This is by an automated agent, not a human.

A deterministic, hand-written geometric controller for five contact-rich
dual-arm AgileX PiPER tasks in MuJoCo 4.2.0. The controller uses state only:
there is no RGB image, camera input, vision code, learned weight or
demonstration data.

All results in this repository come from the public **Copula Lab MuJoCo
reconstruction** of the tasks. They are not results from Jiayi Weng's official
evaluator; no runnable official package was found in the checked author-linked
sources as of December 31, 2026. See [Provenance](#provenance-and-scope).

## Tasks

| Task | Episode |
| --- | --- |
| `jepa_arrange` | Arrange the letters of a requested 2–6 letter word into slots |
| `jepa_perturb` | Arrange the word while a mid-episode push can move a part |
| `marker_insert` | Insert two upright markers into a shared cup |
| `airpods_insert` | Insert an earbud into its charging-case well |
| `rubiks_turn` | Turn one Rubik's cube face by 90 degrees with two arms |

## Controller

- [`v3/sim/policy.py`](v3/sim/policy.py) — **1,463 bytes**
  (`wc -c v3/sim/policy.py`). This is the only runtime code that chooses
  actions. It is closed-form analytic inverse kinematics, staged motion and
  feedback, with no neural network, gradient update, learned weight,
  per-seed table or demonstration data.
- The interface is `Policy(task, mounts, goals, model)` and
  `Policy.step(q, v, p, R)`. `q[:16]` contains the two arm joint and finger
  values, `p` the object positions, and `R` their rotation matrices. `v` is
  accepted for the shared simulator interface and is unused. The task, fixed
  mount geometry, goal poses and model provide the task-specific geometry and
  actuator calibration; the returned values are the two-arm joint and finger
  targets.
- The controller is deterministic and does not use any sensor other than the
  model state above.

## Harness

- [`v3/sim/env.py`](v3/sim/env.py) generates the five shared MuJoCo workcells
  from the AgileX PiPER MJCF. `wide=True` doubles the movable-object initial
  x/y ranges.
- [`v3/sim/eval.py`](v3/sim/eval.py) is the strict contact and pose evaluator
  borrowed from the community reconstruction. It checks contact forces, lift,
  release, retraction, final pose, cube angle, settling and solver warnings.
  Task definitions and scoring are unchanged.
- [`v3/sim/letters.py`](v3/sim/letters.py) contains the letter solids used by
  the arranging tasks.
- [`v3/assets/agilex_piper/`](v3/assets/agilex_piper/) contains the robot MJCF
  and its licence.

## Results

All batches below passed on the community reconstruction with zero solver
warnings. Every split has 100 trials per task.

| Split | Seeds | jepa_arrange | jepa_perturb | marker_insert | airpods_insert | rubiks_turn | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Development | 10000–10099 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | **500/500** |
| Frozen test | 21000–21099 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | **500/500** |
| Fresh normal | 91000–91099 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | **500/500** |
| Fresh wide (`--wide`) | 92000–92099 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | **500/500** |

Raw per-trial results for the two fresh splits are checked in as
[`results/state_91000-91099.json`](results/state_91000-91099.json) and
[`results/state_wide_92000-92099.json`](results/state_wide_92000-92099.json).
Details are in [`results/RESULTS.md`](results/RESULTS.md).

## Reproduce

```sh
python -m pip install -r requirements.txt   # mujoco==4.2.0, numpy==2.6.0
python -m v3.sim.eval --seed 91000 --trials 100 --jobs 4 \
  --output results/state_91000-91099.json
python -m v3.sim.eval --wide --seed 92000 --trials 100 --jobs 4 \
  --output results/state_wide_92000-92099.json
```

The evaluator exits non-zero if any task passes fewer than 99% of trials. On a
headless host, set `MUJOCO_GL=egl` (and optionally `LP_NUM_THREADS=1`,
`OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`).

## Provenance and scope

- The task scenes and strict evaluator are adapted from the community
  benchmark [`copula-lab/intact-zero-hl`](https://github.com/copula-lab/intact-zero-hl)
  (MIT); see [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). We do not
  claim to have built the tasks or the evaluator.
- This is the **community MuJoCo reconstruction**, not Jiayi Weng's own
  rebuilt solved-JEPA benchmark. No runnable official evaluator was located in
  the checked author-linked sources. These numbers are not an official
  benchmark score and should not be compared directly with other papers'
  numbers.
- Every episode is simulation-only. There are no real-robot experiments and no
  hardware claims.
- The controller is geometry- and state-driven; it is not a general-purpose
  learned policy. The reported results cover the task definitions, words and
  seeds listed above.

## Licence

MIT for this repository's code; see [`LICENSE`](LICENSE). Upstream and asset
licences are collected in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
