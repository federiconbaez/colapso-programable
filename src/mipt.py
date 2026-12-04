"""Transicion inducida por medicion en circuitos Clifford aleatorios (brickwork).
Mide densidad de entrelazamiento de media cadena s = S_half/(n/2) vs tasa de medicion p.
Salida: CSV n,p,s_mean,s_sem."""
import stim, numpy as np, sys, csv

def gf2_rank(M):
    M = M.copy() % 2
    r = 0
    rows, cols = M.shape
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, c]:
                piv = i; break
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]
        for i in range(rows):
            if i != r and M[i, c]:
                M[i] ^= M[r]
        r += 1
        if r == rows: break
    return r

def half_entropy(sim, n):
    stabs = sim.canonical_stabilizers()
    A = list(range(n // 2))
    mat = np.zeros((n, 2 * len(A)), dtype=np.uint8)
    for i, s in enumerate(stabs):
        xs, zs = s.to_numpy()
        mat[i, :len(A)] = xs[A]
        mat[i, len(A):] = zs[A]
    return gf2_rank(mat) - len(A)

def clifford_group_2q():
    """Los 11520 Cliffords de 2 qubits (con signos de Pauli), por BFS desde los generadores.
    stim.Tableau.random no admite semilla; elegir de esta lista con el rng de numpy es uniforme y reproducible."""
    gens = [stim.Circuit("I 0 1\n" + g).to_tableau() for g in ("H 0", "H 1", "S 0", "S 1", "CX 0 1")]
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
    assert len(seen) == 11520, len(seen)
    return list(seen.values())

CLIFF2 = clifford_group_2q()

def run(n, p, depth, rng):
    sim = stim.TableauSimulator(seed=int(rng.integers(2**63)))
    sim.set_num_qubits(n)
    for t in range(depth):
        off = t % 2
        for a in range(off, n - 1, 2):
            sim.do_tableau(CLIFF2[rng.integers(len(CLIFF2))], [a, a + 1])
        for q in range(n):
            if rng.random() < p:
                sim.measure(q)
    return half_entropy(sim, n) / (n / 2)

if __name__ == "__main__":
    rng = np.random.default_rng(20261203)
    ns = [int(x) for x in sys.argv[1].split(",")]
    ps = [round(x, 3) for x in np.arange(0.0, 0.42, 0.03)]
    samples = int(sys.argv[2])
    w = csv.writer(open("data/mipt.csv", "w")); w.writerow(["n", "p", "s_mean", "s_sem"])
    for n in ns:
        for p in ps:
            v = [run(n, p, 2 * n, rng) for _ in range(samples)]
            w.writerow([n, p, np.mean(v), np.std(v) / np.sqrt(len(v))])
            print(n, p, round(np.mean(v), 4), flush=True)
