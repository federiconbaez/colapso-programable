"""Genera figures/fig_mipt.png y estima kappa(n) = max_p p*s(p) desde data/mipt.csv."""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

d = pd.read_csv("data/mipt.csv")
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
for n, g in d.groupby("n"):
    ax[0].errorbar(g.p, g.s_mean, yerr=g.s_sem, marker="o", ms=3, label=f"n={n}")
    ax[1].plot(g.p, g.p * g.s_mean, marker="o", ms=3, label=f"n={n}")
    print(f"n={n}  kappa={(g.p * g.s_mean).max():.4f}  p*={g.p[(g.p * g.s_mean).idxmax()]}")
ax[0].axvspan(0.12, 0.18, color="0.85")
ax[0].set_xlabel("p"); ax[0].set_ylabel("s = S_half/(n/2)"); ax[0].legend()
ax[1].set_xlabel("p"); ax[1].set_ylabel("p · s(p)"); ax[1].legend()
plt.tight_layout(); plt.savefig("figures/fig_mipt.png", dpi=200)
