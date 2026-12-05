# La Dimensión Programable del Colapso / The Programmable Dimension of Collapse

Código, datos y PDF de la tesis de Federico Nicolas Baez Rizzo (corpus CORTEX-9, diciembre de 2026).
La tesis tiene 37 capítulos y está en castellano e inglés.

## Qué contiene

| Ruta | Contenido |
|---|---|
| `src/mipt.py` | Simulación de la transición inducida por medición en circuitos de Clifford brickwork monitoreados (Stim). Calcula la densidad de entrelazamiento s = S_{n/2}/(n/2) en función de la tasa de medición p. |
| `src/plot.py` | Genera la Figura 1 y estima κ(n) = max_p p·s(p). |
| `src/kappa_bootstrap.py` | Incertidumbre de κ(n) por bootstrap paramétrico (sesgo, IC 95 %, significancia de la bajada). |
| `paper/` | Nota de 4 páginas en LaTeX (`main.tex`) y PDF (`main.pdf`). |
| `tests/` | Pruebas de cordura de la simulación (`pytest -q`). |
| `docs/` | Resumen de 2 páginas en inglés y castellano (`SUMMARY_EN.md`, `SUMMARY_ES.md`). |
| `data/` | `mipt.csv`: n ∈ {16, 32, 64, 128}, 200 muestras, semilla 20261203 (reproducible: los Cliffords y las mediciones se derivan de la semilla). `mipt_fine.csv`: grilla fina. `mipt_depth4.csv`: verificación con profundidad 4n. `mipt_24samples.csv`: corrida preliminar. |
| `figures/fig_mipt.png` | Figura 1. |
| `src/content.py`, `src/dedic.py`, `src/build.py` | Texto y generador de los PDF (reportlab). |
| `thesis/` | PDF en castellano y en inglés (versión `_STRATA_DOCTORAL`). |

## Reproducir

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest -q                          # pruebas
python3 src/mipt.py 16,32,64,128 200    # ~13 min en CPU de escritorio; --help muestra --seed, --out, --pmin, --pstep
python3 src/plot.py
```

## Resultado central (ESTIMACIÓN)

- s decrece con n para todo p > 0 (n = 16–128, 200 muestras). Por debajo de p ≈ 0,09 la caída es lenta y no se resuelve una meseta de volumen; se acelera más allá de p ≈ 0,12, compatible con el p_c ≈ 0,16 publicado (Li–Chen–Fisher 2019; Gullans–Huse 2020: 0,1593(5)). No se estima p_c.
- κ(n) = max_p p·s(p) en la grilla fina: 0,0339 / 0,0302 / 0,0271 / 0,0254 para n = 16 / 32 / 64 / 128, con p* = 0,11 / 0,08 / 0,08 / 0,07. Cada escalón es significativo (4–6σ) pero se achica; no se extrapola ningún κ_∞.
- Trilema TMP-FNBR (CONJETURA): s(p; n)·p ≤ κ(n). Como κ se define como un máximo, es una reformulación: solo tendría contenido si κ pudiera predecirse desde otra cosa.
- Los datos de 24 muestras y n ≤ 64 (`data/mipt_24samples.csv`) son preliminares y quedan superados por los de 200 muestras.

## Próximo experimento (abierto)

```bash
python3 src/mipt.py 256,512 200 --pmin 0.04 --pmax 0.12 --pstep 0.01 --out data/mipt_large.csv
```

Para ver si κ(n) converge y con qué forma funcional se acerca s(p; n) a su límite. Los resultados que refuten la conjetura son tan bienvenidos como los que la sostengan.

## Limitaciones

Ver el capítulo 37 (SENTINEL). Las principales: n ≤ 128, 200 muestras, grilla de paso 0,01–0,03; resultados válidos solo para Clifford brickwork con mediciones Z en cadenas abiertas.

---

© 2026 Federico Nicolas Baez Rizzo. Las proposiciones con sufijo FNBR son contribución intelectual original, protegida desde su creación por la Ley 11.723 (Argentina) y el Convenio de Berna.
