# Monitored Clifford circuits: a small study of max_p p·s(p)

*Federico Nicolas Baez Rizzo (independent researcher, Buenos Aires). Code, data and thesis: this repository. Status: exploratory, not peer reviewed. Feedback and refutations are welcome.*

## What was done

Brickwork random Clifford circuits on an open chain of n qubits, simulated exactly with Stim (stabilizer tableaux). After each layer of uniform random two-qubit Cliffords, every qubit is measured in Z with probability p. Depth is 2n layers, initial state |0…0⟩. The observable is the half-chain entanglement density

  s = S_{n/2} / (n/2),  with S_A = rank_GF(2)(G|_A) − |A|.

Sweep: n ∈ {16, 32, 64}, p ∈ {0, 0.03, …, 0.39}, 24 samples per point, seed 20261203. The run is fully reproducible (`python3 src/mipt.py 16,32,64 24` regenerates `data/mipt.csv` byte for byte; `pytest` checks the pieces).

## What was found

1. **The transition is where it should be.** For p ≤ 0.09, s varies little with n between 32 and 64 (7–10 %); for p ≥ 0.15 it falls with n (s(0.15) = 0.208 / 0.156 / 0.095 and s(0.18) = 0.130 / 0.099 / 0.049 for n = 16 / 32 / 64). This is compatible with the published p_c ≈ 0.16 for Clifford brickwork (Li–Chen–Fisher 2019: ≈ 0.16; Gullans–Huse 2020: 0.1593(5), periodic boundaries). **No precise p_c is claimed**: n ≤ 64 and 24 samples are not enough for a finite-size scaling collapse.
2. **A product that is maximal inside the volume phase.** Define κ(n) = max_p p·s(p; n) on the grid:

   | n | κ(n) | 95 % interval (bootstrap) | p* |
   |---|---|---|---|
   | 16 | 0.0356 | [0.031, 0.043] | 0.12 |
   | 32 | 0.0300 | [0.028, 0.033] | 0.09 |
   | 64 | 0.0270 | [0.026, 0.029] | 0.09 |

   The maximum sits near p_c/2, well inside the volume phase.

## What is NOT claimed

- κ(n) **has not demonstrably converged**: the point estimates decrease with n, but a parametric bootstrap (`src/kappa_bootstrap.py`) puts each step at about 1.6–1.9σ (2.7σ from n = 16 to 64), so slow continued decrease and saturation are both compatible with the data. No κ_∞ is estimated; κ(64) is at most a tentative upper bound if the trend continues. The upward bias of taking a maximum of noisy values is small (≤ 0.001).
- κ is *defined* as a maximum, so the "bound" s·p ≤ κ(n) is a restatement, not a law. The thesis calls it a conjecture; its content would come only from predicting κ from something else (p_c, the shape of s(p), exponents).
- The p grid has step 0.03, so p* has ±0.015 uncertainty and κ may be slightly underestimated.
- Results hold only for Clifford brickwork with Z measurements. Nothing is claimed for Haar circuits or other gate sets.

## Question for specialists

Is there a known bound or scaling for max_p p·s(p) (a "most extractable information while still in the volume phase" quantity), or a reason it should or should not converge as n → ∞? The next experiment is `python3 src/mipt.py 128,256 200` with a finer grid around p ∈ [0.05, 0.12].

## Reproduce

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest -q
python3 src/mipt.py 16,32,64 24     # ~20 s on a desktop CPU
python3 src/plot.py
python3 src/kappa_bootstrap.py
```

A 3-page note with the same content: `paper/main.pdf` (LaTeX source in `paper/main.tex`).
