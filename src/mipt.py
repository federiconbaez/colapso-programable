"""Transicion inducida por medicion (MIPT) en circuitos Clifford aleatorios brickwork.

Mide la densidad de entrelazamiento de media cadena s = S_{n/2} / (n/2) en funcion de la
tasa de medicion p (cada qubit se mide en Z con probabilidad p tras cada capa de Cliffords).
Salida: CSV con columnas n, p, s_mean, s_sem.

Reproducibilidad: todo el azar (eleccion de Cliffords, que qubits se miden y los resultados
de las mediciones) se deriva de --seed. stim.Tableau.random no admite semilla, por eso los
Cliffords se eligen de la lista completa de 11520 Cliffords de 2 qubits con el rng de numpy.

Uso:
    python3 src/mipt.py 16,32,64 24
    python3 src/mipt.py 128,256 200 --out data/mipt_large.csv
"""
import argparse
import csv
from pathlib import Path

import numpy as np
import stim

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SEED = 20261203
CLIFFORD_2Q_ORDER = 11520  # 720 simplecticas x 16 signos de Pauli


def gf2_rank(M):
    """Rango de una matriz binaria sobre GF(2) (eliminacion gaussiana)."""
    M = M.copy() % 2
    r = 0
    rows, cols = M.shape
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, c]:
                piv = i
                break
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        for i in range(rows):
            if i != r and M[i, c]:
                M[i] ^= M[r]
        r += 1
        if r == rows:
            break
    return r


def half_entropy(sim, n):
    """Entropia de entrelazamiento (en bits) de los primeros n//2 qubits.
    S_A = rango_GF(2)(generadores restringidos a A) - |A|."""
    stabs = sim.canonical_stabilizers()
    A = list(range(n // 2))
    mat = np.zeros((n, 2 * len(A)), dtype=np.uint8)
    for i, s in enumerate(stabs):
        xs, zs = s.to_numpy()
        mat[i, :len(A)] = xs[A]
        mat[i, len(A):] = zs[A]
    return gf2_rank(mat) - len(A)


def clifford_group_2q():
    """Los 11520 Cliffords de 2 qubits (con signos de Pauli), por BFS desde los generadores."""
    gens = [stim.Circuit("I 0 1\n" + g).to_tableau()
            for g in ("H 0", "H 1", "S 0", "S 1", "CX 0 1")]
    ident = stim.Tableau(2)
    seen = {str(ident): ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for t in frontier:
            for g in gens:
                u = t.then(g)
                k = str(u)
                if k not in seen:
                    seen[k] = u
                    nxt.append(u)
        frontier = nxt
    assert len(seen) == CLIFFORD_2Q_ORDER, len(seen)
    return list(seen.values())


_CLIFF2 = None


def cliffords_2q():
    """Lista de Cliffords de 2 qubits, calculada una sola vez."""
    global _CLIFF2
    if _CLIFF2 is None:
        _CLIFF2 = clifford_group_2q()
    return _CLIFF2


def run(n, p, depth, rng):
    """Una realizacion: devuelve s = S_{n/2} / (n/2) al final de `depth` capas.
    El orden de consumo de `rng` es parte del contrato de reproducibilidad: no cambiarlo
    sin regenerar data/mipt.csv."""
    cliff = cliffords_2q()
    sim = stim.TableauSimulator(seed=int(rng.integers(2**63)))
    sim.set_num_qubits(n)
    for t in range(depth):
        off = t % 2
        for a in range(off, n - 1, 2):
            sim.do_tableau(cliff[rng.integers(len(cliff))], [a, a + 1])
        for q in range(n):
            if rng.random() < p:
                sim.measure(q)
    return half_entropy(sim, n) / (n / 2)


def sweep(ns, samples, seed=DEFAULT_SEED, pmax=0.39, pstep=0.03, depth_factor=2, log=print, pmin=0.0):
    """Barrido completo. Devuelve filas (n, p, s_mean, s_sem)."""
    rng = np.random.default_rng(seed)
    ps = [round(x, 3) for x in np.arange(pmin, pmax + pstep / 2, pstep)]
    rows = []
    for n in ns:
        for p in ps:
            v = [run(n, p, depth_factor * n, rng) for _ in range(samples)]
            rows.append((n, p, float(np.mean(v)), float(np.std(v) / np.sqrt(len(v)))))
            log(n, p, round(rows[-1][2], 4))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ns", help="tamanos separados por coma, p. ej. 16,32,64")
    ap.add_argument("samples", type=int, help="realizaciones por punto (n, p)")
    ap.add_argument("--seed", type=int, default=DEFAULT_SEED)
    ap.add_argument("--out", type=Path, default=ROOT / "data" / "mipt.csv")
    ap.add_argument("--pmin", type=float, default=0.0)
    ap.add_argument("--pmax", type=float, default=0.39)
    ap.add_argument("--pstep", type=float, default=0.03)
    ap.add_argument("--depth-factor", type=int, default=2, help="profundidad = depth_factor * n capas")
    a = ap.parse_args()
    ns = [int(x) for x in a.ns.split(",")]
    rows = sweep(ns, a.samples, a.seed, a.pmax, a.pstep, a.depth_factor, log=lambda *x: print(*x, flush=True), pmin=a.pmin)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "p", "s_mean", "s_sem"])
        w.writerows(rows)


if __name__ == "__main__":
    main()
