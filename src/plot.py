"""Genera la Figura 1 y estima kappa(n) = max_p p*s(p) desde data/mipt.csv.

Uso:
    python3 src/plot.py
    python3 src/plot.py --data data/mipt_large.csv --fig /tmp/fig.png
"""
import argparse
from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent


def kappa_table(d):
    """kappa(n) = max_p p*s(p; n), con p* y error estadistico p*s_sem en el maximo."""
    rows = []
    for n, g in d.groupby("n"):
        ps = g.p * g.s_mean
        i = ps.idxmax()
        rows.append(dict(n=n, kappa=ps[i], err=g.p[i] * g.s_sem[i], p_star=g.p[i]))
    return pd.DataFrame(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", type=Path, default=ROOT / "data" / "mipt.csv")
    ap.add_argument("--fig", type=Path, default=ROOT / "figures" / "fig_mipt.png")
    ap.add_argument("--band", type=float, nargs=2, default=(0.12, 0.18), help="banda gris (cota de p_c)")
    ap.add_argument("--paper", action="store_true",
                    help="estilo de publicacion: tipografia mayor, etiquetas matematicas y p* marcado (usar con --fig *.pdf)")
    a = ap.parse_args()
    if a.paper:
        plt.rcParams.update({"font.size": 10, "axes.labelsize": 11, "legend.fontsize": 9, "mathtext.fontset": "cm",
                             "font.family": "serif", "axes.spines.top": False, "axes.spines.right": False})

    d = pd.read_csv(a.data)
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9) if a.paper else (10, 3.6))
    colors = {}
    for n, g in d.groupby("n"):
        ax[0].errorbar(g.p, g.s_mean, yerr=g.s_sem, marker="o", ms=3, label=f"n={n}")
        colors[n] = ax[1].plot(g.p, g.p * g.s_mean, marker="o", ms=3, label=f"n={n}")[0].get_color()
    ax[0].axvspan(*a.band, color="0.85")
    if a.paper:
        for n, g in d.groupby("n"):
            i = (g.p * g.s_mean).idxmax()
            ax[1].plot(g.p[i], g.p[i] * g.s_mean[i], marker="*", ms=11, mec="k", mew=0.6, color=colors[n])
        ax[0].set_xlabel("$p$"); ax[0].set_ylabel(r"$s=S_{n/2}/(n/2)$")
        ax[1].set_xlabel("$p$"); ax[1].set_ylabel(r"$p\,s(p)$")
        ax[0].set_title("(a)", loc="left", fontsize=10); ax[1].set_title("(b)", loc="left", fontsize=10)
    else:
        ax[0].set_xlabel("p"); ax[0].set_ylabel("s = S_half/(n/2)")
        ax[1].set_xlabel("p"); ax[1].set_ylabel("p · s(p)")
    ax[0].legend(); ax[1].legend()
    plt.tight_layout()
    a.fig.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(a.fig, dpi=200)

    for r in kappa_table(d).itertuples():
        print(f"n={r.n}  kappa={r.kappa:.4f} ± {r.err:.4f}  p*={r.p_star}")


if __name__ == "__main__":
    main()
