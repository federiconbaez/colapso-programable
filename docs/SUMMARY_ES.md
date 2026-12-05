# Circuitos de Clifford monitoreados: un estudio pequeño de max_p p·s(p)

*Federico Nicolas Baez Rizzo (investigador independiente, Buenos Aires). Código, datos y tesis: este repositorio. Estado: exploratorio, sin revisión por pares. Se agradecen comentarios y refutaciones. Nota de 4 páginas con el mismo contenido (en inglés): `paper/main.pdf`.*

## Qué se hizo

Circuitos de Clifford aleatorios brickwork en una cadena abierta de n qubits, simulados de forma exacta con Stim (tableaux de estabilizadores). Tras cada capa de Cliffords uniformes de dos qubits, cada qubit se mide en Z con probabilidad p. Profundidad 2n capas, estado inicial |0…0⟩. El observable es la densidad de entrelazamiento de media cadena

  s = S_{n/2} / (n/2),  con S_A = rango_GF(2)(G|_A) − |A|.

Barridos: n ∈ {16, 32, 64, 128}, 200 muestras por punto; p ∈ {0, 0,03, …, 0,39} (grilla gruesa) y p ∈ {0,05, …, 0,12} con paso 0,01 (grilla fina). Semilla 20261203. Todo es reproducible: el azar completo deriva de la semilla (`python3 src/mipt.py 16,32,64,128 200` regenera `data/mipt.csv` byte a byte; `pytest` verifica las piezas). Una verificación de profundidad con 4n capas (n = 32, 64, 128; p = 0,06 y 0,09) no muestra subsaturación sistemática (cambios de pocos por ciento, signos mixtos).

## Qué se encontró

1. **s decrece con n para todo p > 0.** El cociente s(2n)/s(n) es 0,93–0,96 en p = 0,06, ≈ 0,9 en p = 0,09, 0,78–0,88 en p = 0,12, 0,61–0,70 en p = 0,15 y 0,49–0,60 en p = 0,18. Por debajo de p ≈ 0,09 la caída es lenta y casi constante: **no se resuelve una meseta de ley de volumen hasta n = 128**. La caída se acelera más allá de p ≈ 0,12, compatible con el p_c ≈ 0,16 publicado para Clifford brickwork (Li–Chen–Fisher 2019: ≈ 0,16; Gullans–Huse 2020: 0,1593(5), bordes periódicos). **No se estima p_c.**
2. **κ(n) = max_p p·s(p; n) sigue bajando, con escalones cada vez menores.**

   | n | κ(n), grilla fina | IC 95 % (bootstrap) | p* |
   |---|---|---|---|
   | 16 | 0,0339 | [0,033; 0,036] | 0,11 |
   | 32 | 0,0302 | [0,030; 0,031] | 0,08 |
   | 64 | 0,0271 | [0,027; 0,028] | 0,08 |
   | 128 | 0,0254 | [0,025; 0,026] | 0,07 |

   Cada escalón es estadísticamente significativo (4,0σ, 6,4σ, 6,3σ; grilla gruesa 3,2σ, 4,6σ, 5,5σ) pero se achica: 0,0037, 0,0031, 0,0016. El sesgo al alza de tomar un máximo de valores con ruido es ≤ 0,0007. Son incertidumbres estadísticas solamente.

## Qué NO se afirma

- No se extrapola ningún límite κ_∞. Como s(p; n) todavía deriva con n a p pequeño, un límite por debajo de 0,025 es plausible.
- κ está *definido* como un máximo, así que la "cota" s·p ≤ κ(n) es una reformulación, no una ley. Solo tendría contenido si κ pudiera predecirse desde otra cosa (p_c, la forma de s(p), exponentes).
- p_c no se estima ni se contrasta, y no se afirma una fase de volumen con estos datos solos.
- p* deriva de 0,11 a 0,07, así que "p* ≈ p_c/2" vale solo de forma laxa.
- Los resultados valen solo para Clifford brickwork con mediciones en Z en cadenas abiertas.

## Pregunta para especialistas

¿Tiene max_p p·s(p; n) un límite finito, o una cota o forma de escala? Equivalentemente: ¿con qué forma funcional (ley de potencia, logarítmica o una meseta a tamaños mayores) se acerca s(p; n) a su límite de n grande para p < p_c? El próximo experimento es n = 256, 512 con una grilla más fina en p ∈ [0,04; 0,12].

## Reproducir

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest -q
python3 src/mipt.py 16,32,64,128 200     # ~13 min en una CPU de escritorio
python3 src/mipt.py 16,32,64,128 200 --pmin 0.05 --pmax 0.12 --pstep 0.01 --out data/mipt_fine.csv
python3 src/plot.py
python3 src/kappa_bootstrap.py
python3 src/kappa_bootstrap.py --data data/mipt_fine.csv
```
