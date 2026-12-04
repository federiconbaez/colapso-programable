"""Incertidumbre de kappa(n) = max_p p*s(p; n) por bootstrap parametrico.

Cada s(p; n) se remuestrea como Normal(s_mean, s_sem) (independientes entre puntos de la grilla)
y se recalcula el maximo. Cuantifica (i) el sesgo al alza de tomar un maximo de valores con ruido,
(ii) un intervalo del 95 % para kappa(n) y (iii) la probabilidad de que kappa decrezca entre tamanos.
Limites: trata s_mean como verdad (plug-in), no incluye el error de discretizacion de la grilla en p,
y s_sem de data/mipt.csv usa std con ddof=0 (subestima ~2 % con 24 muestras).

Uso:  python3 src/kappa_bootstrap.py [--data data/mipt.csv] [--draws 20000] [--seed 0]
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent


def kappa_draws(g, draws, rng):
    g = g.sort_values("p")
    p, m, e = g.p.values, g.s_mean.values, g.s_sem.values
    obs = float((p * m).max())
    sim = (p * (m + e * rng.standard_normal((draws, len(p))))).max(axis=1)
    return obs, sim


def analyze(d, draws=20000, seed=0):
    rng = np.random.default_rng(seed)
    obs, sim = {}, {}
    for n, g in d.groupby("n"):
        obs[n], sim[n] = kappa_draws(g, draws, rng)
    table = [dict(n=n, kappa=obs[n], bias=float(sim[n].mean() - obs[n]), sd=float(sim[n].std()),
                  lo=float(np.percentile(sim[n], 2.5)), hi=float(np.percentile(sim[n], 97.5))) for n in obs]
    ns = sorted(obs)
    steps = []
    for a, b in zip(ns, ns[1:]):
        diff = sim[a] - sim[b]
        steps.append(dict(a=a, b=b, diff=obs[a] - obs[b], sd=float(diff.std()), p_pos=float((diff > 0).mean())))
    if len(ns) > 2:
        diff = sim[ns[0]] - sim[ns[-1]]
        steps.append(dict(a=ns[0], b=ns[-1], diff=obs[ns[0]] - obs[ns[-1]], sd=float(diff.std()),
                          p_pos=float((diff > 0).mean())))
    return table, steps


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", type=Path, default=ROOT / "data" / "mipt.csv")
    ap.add_argument("--draws", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    table, steps = analyze(pd.read_csv(a.data), a.draws, a.seed)
    for r in table:
        print(f"n={r['n']}  kappa={r['kappa']:.4f}  sesgo=+{r['bias']:.4f}  sd={r['sd']:.4f}  IC95=[{r['lo']:.4f}, {r['hi']:.4f}]")
    for s in steps:
        print(f"kappa({s['a']}) - kappa({s['b']}) = {s['diff']:.4f} ± {s['sd']:.4f}  ({s['diff'] / s['sd']:.1f} sigma)  P(>0)={s['p_pos']:.3f}")


if __name__ == "__main__":
    main()
