# La Dimensión Programable del Colapso / The Programmable Dimension of Collapse

Código, datos y PDF de la tesis de Federico Nicolas Baez Rizzo (corpus CORTEX-9, diciembre de 2026).
La tesis tiene 37 capítulos y está en castellano e inglés.

## Qué contiene

| Ruta | Contenido |
|---|---|
| `src/mipt.py` | Simulación de la transición inducida por medición en circuitos de Clifford brickwork monitoreados (Stim). Calcula la densidad de entrelazamiento s = S_{n/2}/(n/2) en función de la tasa de medición p. |
| `src/plot.py` | Genera la Figura 1 y estima κ(n) = max_p p·s(p). |
| `src/kappa_bootstrap.py` | Incertidumbre de κ(n) por bootstrap paramétrico (sesgo, IC 95 %, significancia de la bajada). |
| `paper/` | Nota de 3 páginas en LaTeX (`main.tex`) y PDF (`main.pdf`). |
| `tests/` | Pruebas de cordura de la simulación (`pytest -q`). |
| `docs/` | Resumen de 2 páginas en inglés y castellano (`SUMMARY_EN.md`, `SUMMARY_ES.md`). |
| `data/mipt.csv` | Resultados usados en la tesis: n ∈ {16, 32, 64}, 24 muestras por punto, semilla 20261203 (reproducible: los Cliffords y las mediciones se derivan de esa semilla). |
| `figures/fig_mipt.png` | Figura 1. |
| `src/content.py`, `src/dedic.py`, `src/build.py` | Texto y generador de los PDF (reportlab). |
| `thesis/` | PDF en castellano y en inglés (versión `_STRATA_DOCTORAL`). |

## Reproducir

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest -q                          # pruebas
python3 src/mipt.py 16,32,64 24    # ~20 s en CPU de escritorio; --help muestra --seed, --out, --pstep
python3 src/plot.py
```

## Resultado central (ESTIMACIÓN)

- El cambio de régimen (volumen → área) ocurre en 0,12 < p_c < 0,18, compatible con el p_c ≈ 0,16 publicado para Clifford brickwork.
- κ(16) = 0,036, κ(32) = 0,030 y κ(64) = 0,027, con el óptimo en p* = 0,09 (0,12 para n = 16) ≈ p_c/2. κ(n) todavía decrece: no hay convergencia demostrada.
- Trilema TMP-FNBR (CONJETURA): s(p; n)·p ≤ κ(n).

## Próximo experimento (abierto)

```bash
python3 src/mipt.py 128,256 200
```

Para ver si κ(n) converge o sigue decreciendo con n. Los resultados que refuten la conjetura son tan bienvenidos como los que la sostengan.

## Limitaciones

Ver el capítulo 37 (SENTINEL). Las principales: n ≤ 64, 24 muestras, grilla de paso 0,03; resultados válidos solo para Clifford brickwork con mediciones Z.

---

© 2026 Federico Nicolas Baez Rizzo. Las proposiciones con sufijo FNBR son contribución intelectual original, protegida desde su creación por la Ley 11.723 (Argentina) y el Convenio de Berna.
