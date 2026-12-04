# Circuitos de Clifford monitoreados: un estudio pequeño de max_p p·s(p)

*Federico Nicolas Baez Rizzo (investigador independiente, Buenos Aires). Código, datos y tesis: este repositorio. Estado: exploratorio, sin revisión por pares. Se agradecen comentarios y refutaciones.*

## Qué se hizo

Circuitos de Clifford aleatorios brickwork en una cadena abierta de n qubits, simulados de forma exacta con Stim (tableaux de estabilizadores). Tras cada capa de Cliffords uniformes de dos qubits, cada qubit se mide en Z con probabilidad p. Profundidad 2n capas, estado inicial |0…0⟩. El observable es la densidad de entrelazamiento de media cadena

  s = S_{n/2} / (n/2),  con S_A = rango_GF(2)(G|_A) − |A|.

Barrido: n ∈ {16, 32, 64}, p ∈ {0, 0,03, …, 0,39}, 24 muestras por punto, semilla 20261203. La corrida es totalmente reproducible (`python3 src/mipt.py 16,32,64 24` regenera `data/mipt.csv` byte a byte; `pytest` verifica las piezas).

## Qué se encontró

1. **La transición aparece donde debe.** Para p ≤ 0,09, s varía poco con n entre 32 y 64 (7–10 %); para p ≥ 0,15 cae al crecer n (s(0,15) = 0,208 / 0,156 / 0,095 y s(0,18) = 0,130 / 0,099 / 0,049 para n = 16 / 32 / 64). Es compatible con el p_c ≈ 0,16 publicado para Clifford brickwork. **No se reclama un p_c preciso**: con n ≤ 64 y 24 muestras no alcanza para un colapso por tamaño finito.
2. **Un producto que es máximo dentro de la fase de volumen.** Se define κ(n) = max_p p·s(p; n) sobre la grilla:

   | n | κ(n) | p* |
   |---|---|---|
   | 16 | 0,036 ± 0,004 | 0,12 |
   | 32 | 0,030 ± 0,002 | 0,09 |
   | 64 | 0,027 ± 0,001 | 0,09 |

   El máximo queda cerca de p_c/2, bien dentro de la fase de volumen.

## Qué NO se afirma

- κ(n) **no convergió**: sigue bajando con n, así que no se estima ningún κ_∞. κ(64) es, a lo sumo, una cota superior tentativa si la tendencia continúa.
- κ está *definido* como un máximo, así que la "cota" s·p ≤ κ(n) es una reformulación, no una ley. La tesis la llama conjetura; solo tendría contenido si κ pudiera predecirse desde otra cosa (p_c, la forma de s(p), exponentes).
- La grilla de p tiene paso 0,03: p* tiene ±0,015 de incertidumbre y κ puede estar algo subestimado.
- Los resultados valen solo para Clifford brickwork con mediciones en Z. No se afirma nada para circuitos de Haar u otros conjuntos de compuertas.

## Pregunta para especialistas

¿Se conoce una cota o una ley de escala para max_p p·s(p) (algo como "la máxima información extraíble sin salir de la fase de volumen"), o una razón por la que debería o no converger cuando n → ∞? El próximo experimento es `python3 src/mipt.py 128,256 200` con una grilla más fina en p ∈ [0,05, 0,12].

## Reproducir

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest -q
python3 src/mipt.py 16,32,64 24     # ~20 s en una CPU de escritorio
python3 src/plot.py
```
