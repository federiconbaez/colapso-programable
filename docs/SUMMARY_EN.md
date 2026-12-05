# Monitored Clifford circuits: a small study of max_p p·s(p)

*Federico Nicolas Baez Rizzo (independent researcher, Buenos Aires). Code, data and thesis: this repository. Status: exploratory, not peer reviewed. Feedback and refutations are welcome. A 4-page note with the same content: `paper/main.pdf`.*

## What was done

Brickwork random Clifford circuits on an open chain of n qubits, simulated exactly with Stim (stabilizer tableaux). After each layer of uniform random two-qubit Cliffords, every qubit is measured in Z with probability p. Depth is 2n layers, initial state |0…0⟩. The observable is the half-chain entanglement density

  s = S_{n/2} / (n/2),  with S_A = rank_GF(2)(G|_A) − |A|.

Sweeps: n ∈ {16, 32, 64, 128}, 200 samples per point; p ∈ {0, 0.03, …, 0.39} (main grid) and p ∈ {0.05, …, 0.12} with step 0.01 (fine grid). Seed 20261203. Everything is reproducible: all randomness derives from the seed (`python3 src/mipt.py 16,32,64,128 200` regenerates `data/mipt.csv` byte for byte; `pytest` checks the pieces). A depth check with 4n layers (n = 32, 64, 128; p = 0.06, 0.09) shows no systematic under-saturation (changes of a few percent, mixed signs).

## What was found

1. **s decreases with n at every p > 0.** The ratio s(2n)/s(n) is 0.93–0.96 at p = 0.06, ≈ 0.9 at p = 0.09, 0.78–0.88 at p = 0.12, 0.61–0.70 at p = 0.15 and 0.49–0.60 at p = 0.18. Below p ≈ 0.09 the decrease is slow and nearly constant: **no volume-law plateau is resolved up to n = 128**. The decrease accelerates beyond p ≈ 0.12, compatible with the published p_c ≈ 0.16 for Clifford brickwork (Li–Chen–Fisher 2019: ≈ 0.16; Gullans–Huse 2020: 0.1593(5), periodic boundaries). **p_c is not estimated.**
2. **κ(n) = max_p p·s(p; n) keeps decreasing, with shrinking steps.**

   | n | κ(n), fine grid | 95 % interval (bootstrap) | p* |
   |---|---|---|---|
   | 16 | 0.0339 | [0.033, 0.036] | 0.11 |
   | 32 | 0.0302 | [0.030, 0.031] | 0.08 |
   | 64 | 0.0271 | [0.027, 0.028] | 0.08 |
   | 128 | 0.0254 | [0.025, 0.026] | 0.07 |

   Each step is statistically significant (4.0σ, 6.4σ, 6.3σ; main grid 3.2σ, 4.6σ, 5.5σ) but shrinks: 0.0037, 0.0031, 0.0016. The upward bias of taking a maximum of noisy values is ≤ 0.0007. These are statistical uncertainties only.

## What is NOT claimed

- No limit κ_∞ is extrapolated. Since s(p; n) still drifts with n at small p, a limit below 0.025 is plausible.
- κ is *defined* as a maximum, so the "bound" s·p ≤ κ(n) is a restatement, not a law. It would gain content only if κ could be predicted from something else (p_c, the shape of s(p), exponents).
- p_c is neither estimated nor tested, and no volume-law phase is claimed from these data alone.
- p* drifts from 0.11 to 0.07, so "p* ≈ p_c/2" holds only loosely.
- Results hold for Clifford brickwork with Z measurements on open chains only.

## Question for specialists

Does max_p p·s(p; n) have a finite limit, or a bound or scaling form? Equivalently: with what functional form (power law, logarithmic, or a plateau at larger sizes) does s(p; n) approach its large-n limit for p < p_c? The next experiment is n = 256, 512 with a finer grid in p ∈ [0.04, 0.12].

## Reproduce

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest -q
python3 src/mipt.py 16,32,64,128 200     # ~13 min on a desktop CPU
python3 src/mipt.py 16,32,64,128 200 --pmin 0.05 --pmax 0.12 --pstep 0.01 --out data/mipt_fine.csv
python3 src/plot.py
python3 src/kappa_bootstrap.py
python3 src/kappa_bootstrap.py --data data/mipt_fine.csv
```
