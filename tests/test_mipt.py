"""Pruebas de cordura de src/mipt.py. Ejecutar: pytest -q"""
import sys
from pathlib import Path

import numpy as np
import stim

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import mipt  # noqa: E402


def test_gf2_rank_known_matrices():
    assert mipt.gf2_rank(np.eye(4, dtype=np.uint8)) == 4
    assert mipt.gf2_rank(np.zeros((3, 3), dtype=np.uint8)) == 0
    dep = np.array([[1, 0, 1], [0, 1, 1], [1, 1, 0]], dtype=np.uint8)  # fila3 = fila1 + fila2
    assert mipt.gf2_rank(dep) == 2


def test_half_entropy_product_and_bell():
    prod = stim.TableauSimulator()
    prod.set_num_qubits(4)
    assert mipt.half_entropy(prod, 4) == 0
    bell = stim.TableauSimulator()
    bell.set_num_qubits(4)
    bell.h(0); bell.cnot(0, 2)  # un par de Bell que cruza el corte {0,1}|{2,3}
    assert mipt.half_entropy(bell, 4) == 1
    both = stim.TableauSimulator()
    both.set_num_qubits(4)
    both.h(0); both.cnot(0, 2); both.h(1); both.cnot(1, 3)
    assert mipt.half_entropy(both, 4) == 2


def test_clifford_group_has_11520_distinct_elements():
    cl = mipt.cliffords_2q()
    assert len(cl) == mipt.CLIFFORD_2Q_ORDER
    assert len({str(t) for t in cl}) == mipt.CLIFFORD_2Q_ORDER


def test_run_is_reproducible_and_seed_dependent():
    a = mipt.run(8, 0.1, 16, np.random.default_rng(7))
    b = mipt.run(8, 0.1, 16, np.random.default_rng(7))
    assert a == b
    others = {mipt.run(8, 0.1, 16, np.random.default_rng(s)) for s in range(8, 20)}
    assert len(others | {a}) > 1


def test_extreme_rates():
    rng = np.random.default_rng(1)
    assert mipt.run(16, 0.0, 32, rng) > 0.7      # sin medir: casi entrelazamiento maximo
    assert mipt.run(16, 1.0, 32, rng) == 0.0     # medir todo siempre: estado producto


def test_sweep_is_reproducible():
    r1 = mipt.sweep([8], 3, seed=5, pmax=0.06, pstep=0.03, log=lambda *a: None)
    r2 = mipt.sweep([8], 3, seed=5, pmax=0.06, pstep=0.03, log=lambda *a: None)
    assert r1 == r2 and len(r1) == 3


def test_kappa_bootstrap_on_synthetic_data():
    import pandas as pd
    import kappa_bootstrap as kb
    p = np.round(np.arange(0.0, 0.4, 0.03), 3)
    rows = [(n, x, (1 - x / 0.2) * (1 + 1.0 / n), 0.005) for n in (16, 64) for x in p]
    d = pd.DataFrame(rows, columns=["n", "p", "s_mean", "s_sem"])
    table, steps = kb.analyze(d, draws=2000, seed=1)
    assert all(r["lo"] <= r["kappa"] + 5 * r["sd"] and r["hi"] >= r["kappa"] - 5 * r["sd"] for r in table)
    assert all(r["bias"] >= -1e-3 for r in table)   # el maximo de valores ruidosos no sesga a la baja
    assert steps[0]["diff"] > 0 and steps[0]["p_pos"] > 0.9   # n=16 tiene kappa mayor por construccion
