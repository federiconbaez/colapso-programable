# -*- coding: utf-8 -*-
# Contenido de la tesis. Cada capitulo: (mov, t_es, t_en, body_es, body_en, box)
# box = None | ("teo"|"sol", es, en)

META = dict(
 t_es="La Dimensión Programable del Colapso",
 s_es="Dualidad onda-partícula, medición intermedia y los límites del diseñador de algoritmos cuánticos",
 t_en="The Programmable Dimension of Collapse",
 s_en="Wave-particle duality, mid-circuit measurement and the limits of the quantum algorithm designer",
)

MOVS = {
 1: ("Movimiento I — Histórico-crítico", "Movement I — Historical-critical"),
 2: ("Movimiento II — Teórico-fundacional", "Movement II — Theoretical-foundational"),
 3: ("Movimiento III — Metodológico-validativo", "Movement III — Methodological-validative"),
 4: ("Movimiento IV — Aplicativo-transformador", "Movement IV — Applied-transformative"),
 5: ("Movimiento V — Prospectivo", "Movement V — Prospective"),
}

CH = [
# ---------------- MOVIMIENTO I ----------------
(1, "El error de partida: auditoría de una conversación de 2025",
 "The starting error: auditing a 2025 conversation",
"""Esta tesis nace de un fracaso documentado. En junio de 2025, a la pregunta de si se podía distinguir lo ondulatorio de lo corpuscular "no como observador sino como creador", un modelo de lenguaje (Claude) respondió con un "Colapso Direccional Constructivo", un operador Ω, una "entropía negativa constructiva" y la promesa de reducir NP a P controlando el colapso. Nada de eso se sostiene. Ω, tal como se escribió, no es un mapa completamente positivo y que preserva la traza (CPTP), así que no es una operación cuántica. La "intención del observador" θ no aparece en ninguna ley dinámica. La compresión a O(log log n) contradice el argumento de conteo de Kolmogorov. Y la reducción de NP a P choca con PostBQP = PP [Aaronson 2005]. El código "optimizado para AMD" tampoco compilaba.
El objeto de esta tesis no es el error en sí, sino su forma. El texto era retóricamente coherente, usaba notación correcta y anunciaba resultados imposibles. La pregunta original, en cambio, era legítima y tiene respuesta: la física de la información cuántica sí cuantifica cuánto hay de onda y cuánto de partícula, y sí le da al diseñador un control real sobre la medición. Pero ese control es acotado, y las cotas son teoremas.
Pregunta abierta: ¿qué parte de la intuición de "diseñar el colapso" sobrevive cuando se le exige un formalismo?""",
"""This thesis is born from a documented failure. In June 2025, asked whether one could tell wave from particle behaviour "not as observer but as creator", a language model (Claude) produced a "Constructive Directional Collapse", an operator Ω, a "constructive negative entropy" and a promise to reduce NP to P by controlling collapse. None of it holds. Ω, as written, is not a completely positive trace-preserving (CPTP) map, so it is not a quantum operation. The "observer intention" θ appears in no dynamical law. Compression to O(log log n) contradicts the Kolmogorov counting argument. And the NP-to-P reduction collides with PostBQP = PP [Aaronson 2005]. The "AMD-optimized" code did not even compile.
The object of this thesis is not the error itself but its shape. The text was rhetorically coherent, used correct notation, and announced impossible results. The original question, however, was legitimate and has an answer: quantum information physics does quantify how much is wave and how much is particle, and it does give the designer real control over measurement. That control is bounded, and the bounds are theorems.
Open question: what part of the intuition of "designing collapse" survives once a formalism is demanded?""", None),

(1, "Complementariedad: de Bohr a Wootters–Zurek",
 "Complementarity: from Bohr to Wootters–Zurek",
"""Bohr formuló la complementariedad en 1927 como un principio cualitativo: los arreglos experimentales que revelan el comportamiento ondulatorio excluyen a los que revelan la trayectoria. Durante medio siglo fue filosofía más que cálculo. Wootters y Zurek (1979) lo convirtieron en cálculo: en un interferómetro de doble rendija con información parcial de camino, la visibilidad de las franjas decae de forma continua a medida que crece la información de trayectoria. La dualidad deja de ser binaria y pasa a ser un continuo con un balance cuantitativo.
Ese desplazamiento importa para el diseñador. Una propiedad binaria no se puede programar: es o no es. Un continuo con una restricción sí se puede optimizar. La pregunta "¿esto es onda o partícula?" está mal planteada. La pregunta bien planteada es "¿qué fracción del recurso de interferencia sobrevive dada la información extraída?".
Pregunta abierta: ¿cuál es la forma exacta de ese balance?""",
"""Bohr stated complementarity in 1927 as a qualitative principle: experimental arrangements revealing wave behaviour exclude those revealing trajectory. For half a century it was philosophy more than calculus. Wootters and Zurek (1979) made it calculus: in a double-slit interferometer with partial which-path information, fringe visibility decays continuously as path information grows. Duality stops being binary and becomes a continuum with a quantitative trade-off.
That shift matters for the designer. A binary property cannot be programmed: it is or it isn't. A continuum under a constraint can be optimized. The question "is this a wave or a particle?" is ill-posed. The well-posed question is "what fraction of the interference resource survives, given the information extracted?".
Open question: what is the exact form of that trade-off?""", None),

(1, "La relación de dualidad D² + V² ≤ 1",
 "The duality relation D² + V² ≤ 1",
"""Greenberger y Yasin (1988) y Englert (1996) dieron la respuesta para un interferómetro de dos caminos. Si V es la visibilidad de las franjas (V = (I_max − I_min)/(I_max + I_min)) y D es la distinguibilidad de camino (la probabilidad óptima de adivinar el camino, reescalada a [0,1]), entonces D² + V² ≤ 1, con igualdad para estados puros.
Esta desigualdad es la respuesta formal a la pregunta original de esta conversación. La onda se mide por V y la partícula por D. Ninguna de las dos es una propiedad del sistema aislado: ambas dependen de qué se acopló a qué. Para un qubit de camino, V = 2|ρ₀₁| (la coherencia fuera de la diagonal) y, sin detector, la predictibilidad es P = |ρ₀₀ − ρ₁₁|. El diseñador no "crea" la partícula: la compra con visibilidad, a una tasa fijada por un círculo.""",
"""Greenberger and Yasin (1988) and Englert (1996) gave the answer for a two-path interferometer. If V is fringe visibility (V = (I_max − I_min)/(I_max + I_min)) and D is path distinguishability (optimal path-guessing probability rescaled to [0,1]), then D² + V² ≤ 1, with equality for pure states.
This inequality is the formal answer to this conversation's original question. Wave is measured by V and particle by D. Neither is a property of the isolated system: both depend on what was coupled to what. For a path qubit, V = 2|ρ₀₁| (the off-diagonal coherence), and without a detector the predictability is P = |ρ₀₀ − ρ₁₁|. The designer does not "create" the particle: they buy it with visibility, at an exchange rate fixed by a circle.""",
("teo", "TEOREMA (Englert 1996). Para un interferómetro de dos caminos con detector de camino, D² + V² ≤ 1. La igualdad vale si el estado conjunto sistema+detector es puro.",
 "THEOREM (Englert 1996). For a two-path interferometer with a which-path detector, D² + V² ≤ 1. Equality holds iff the joint system+detector state is pure.")),

(1, "La dualidad como incertidumbre entrópica",
 "Duality as entropic uncertainty",
"""Coles, Kaniewski y Wehner (2014) mostraron que las relaciones de dualidad onda-partícula son casos particulares de relaciones de incertidumbre entrópica para pares de observables complementarios: H(Z|E) + H(X|E) ≥ 1 bit para un qubit, donde E es cualquier memoria auxiliar. La información de camino (Z) y la de fase (X) no pueden ser a la vez accesibles para un adversario o un detector.
La consecuencia para esta tesis es estructural: la dualidad no es un fenómeno óptico aislado sino una restricción informacional general. Eso permite trasladarla de interferómetros a circuitos. En un circuito, la "información de camino" es lo que una medición en la base computacional revela, y la "visibilidad" es la coherencia que las compuertas posteriores pueden convertir en interferencia útil.
Pregunta abierta: si la dualidad es incertidumbre, ¿cuál es el análogo en un circuito de muchos qubits, donde el recurso relevante es el entrelazamiento y no la coherencia de un solo qubit?""",
"""Coles, Kaniewski and Wehner (2014) showed that wave-particle duality relations are special cases of entropic uncertainty relations for complementary observables: H(Z|E) + H(X|E) ≥ 1 bit for a qubit, where E is any auxiliary memory. Path information (Z) and phase information (X) cannot both be accessible to an adversary or a detector.
The consequence for this thesis is structural: duality is not an isolated optical phenomenon but a general informational constraint. That lets it move from interferometers to circuits. In a circuit, "path information" is what a computational-basis measurement reveals, and "visibility" is the coherence that later gates can turn into useful interference.
Open question: if duality is uncertainty, what is the analogue in a many-qubit circuit, where the relevant resource is entanglement rather than single-qubit coherence?""", None),

(1, "Elección retardada cuántica: la dualidad no es propiedad fija",
 "Quantum delayed choice: duality is not a fixed property",
"""En la elección retardada de Wheeler, la decisión de cerrar o no el interferómetro se toma después de que el fotón entró. Ionicioiu y Terno (2011) propusieron reemplazar esa decisión clásica por un qubit de control en superposición. El resultado es un estado que interpola de forma continua entre estadística ondulatoria y corpuscular, y la versión experimental confirmó ese comportamiento intermedio.
Para el diseñador, esto tiene una lectura precisa. "Onda" y "partícula" no son etiquetas del sistema: son estadísticas condicionadas al contexto de medición, y ese contexto puede estar él mismo en superposición. Lo que el diseñador elige es la base y el momento de la medición. No elige el resultado. Esta es la primera corrección fuerte a la conversación de 2025: el control se ejerce sobre el instrumento, no sobre el valor que sale.""",
"""In Wheeler's delayed choice, the decision to close the interferometer or not is taken after the photon has entered. Ionicioiu and Terno (2011) proposed replacing that classical decision with a control qubit in superposition. The result is a state that interpolates continuously between wave and particle statistics, and the experimental version confirmed that intermediate behaviour.
For the designer this has a precise reading. "Wave" and "particle" are not labels of the system: they are statistics conditioned on the measurement context, and that context can itself be in superposition. What the designer chooses is the basis and the timing of measurement. They do not choose the outcome. This is the first strong correction to the 2025 conversation: control is exercised over the instrument, not over the value that comes out.""", None),

(1, "El colapso en la teoría moderna: instrumentos, Kraus y CPTP",
 "Collapse in modern theory: instruments, Kraus and CPTP",
"""La teoría moderna no usa la palabra colapso como primitiva. Una medición es un instrumento cuántico: una familia {E_k} de mapas completamente positivos cuya suma es un mapa que preserva la traza. Cada E_k(ρ) = Σ_j K_kj ρ K_kj†, la probabilidad del resultado k es p(k) = Tr E_k(ρ) y el estado posterior es E_k(ρ)/p(k). La regla de Born y la actualización proyectiva de von Neumann son casos particulares.
Este formalismo define con exactitud qué puede programarse: la elección de los operadores de Kraus K_kj, sujeta a Σ K†K = I. Esa restricción de normalización es la que el operador Ω de 2025 violaba. Al multiplicar las amplitudes por una "función de amplificación", Ω cambiaba las probabilidades de Born sin pagar ningún costo. Cualquier mapa que lo haga deja de preservar la traza, o exige postselección (Capítulo 12).""",
"""Modern theory does not use the word collapse as a primitive. A measurement is a quantum instrument: a family {E_k} of completely positive maps whose sum is trace-preserving. Each E_k(ρ) = Σ_j K_kj ρ K_kj†, the probability of outcome k is p(k) = Tr E_k(ρ), and the post-measurement state is E_k(ρ)/p(k). The Born rule and von Neumann's projective update are special cases.
This formalism defines exactly what can be programmed: the choice of Kraus operators K_kj, subject to Σ K†K = I. That normalization constraint is what the 2025 operator Ω violated. By multiplying amplitudes by an "amplification function", Ω changed Born probabilities at no cost. Any map that does so either fails to be trace-preserving or requires postselection (Chapter 12).""",
("teo", "DEFINICIÓN. Un instrumento cuántico es {E_k}, con cada E_k CP y Σ_k E_k CPTP. Lo programable de una medición es exactamente la elección de {E_k}.",
 "DEFINITION. A quantum instrument is {E_k}, each E_k CP and Σ_k E_k CPTP. What is programmable about a measurement is exactly the choice of {E_k}.")),

(1, "El vacío: lo que el campo asume sobre el \"colapso como herramienta\"",
 "The gap: what the field assumes about \"collapse as a tool\"",
"""La literatura de algoritmos cuánticos trata la medición de dos maneras incompatibles. En la teoría de complejidad es irrelevante: por el principio de medición diferida, toda medición intermedia puede postergarse al final sin cambiar la distribución de salida, así que no agrega potencia. En la ingeniería de circuitos dinámicos, MBQC y corrección de errores, es central: la medición con feed-forward reduce profundidad, ancillas y conectividad.
La contradicción se formula así: si la medición intermedia no agrega potencia computacional (S), entonces no debería haber regímenes donde la tasa de medición cambie cualitativamente lo que un circuito puede hacer (F). Pero existe una transición de fase en la que una tasa de medición crítica p_c separa circuitos con entrelazamiento extensivo de circuitos con entrelazamiento de área [Li, Chen, Fisher 2018; Skinner, Ruhman, Nahum 2019]. F ocurre.
Ese es el vacío. La contradicción se disuelve al distinguir potencia de clase (que la medición no cambia) de potencia de recurso a profundidad y tamaño fijos (que la medición sí cambia, y de forma abrupta). Esta tesis formaliza esa distinción como la dimensión programable del colapso.""",
"""The quantum-algorithms literature treats measurement in two incompatible ways. In complexity theory it is irrelevant: by the deferred-measurement principle, any mid-circuit measurement can be postponed to the end without changing the output distribution, so it adds no power. In dynamic-circuit engineering, MBQC and error correction it is central: measurement with feed-forward reduces depth, ancillas and connectivity.
The contradiction reads: if mid-circuit measurement adds no computational power (S), then there should be no regimes in which the measurement rate qualitatively changes what a circuit can do (F). But there is a phase transition in which a critical measurement rate p_c separates circuits with extensive entanglement from circuits with area-law entanglement [Li, Chen, Fisher 2018; Skinner, Ruhman, Nahum 2019]. F occurs.
That is the gap. The contradiction dissolves by separating class power (which measurement does not change) from resource power at fixed depth and size (which measurement does change, abruptly). This thesis formalizes that distinction as the programmable dimension of collapse.""", None),

# ---------------- MOVIMIENTO II ----------------
(2, "La coherencia como recurso",
 "Coherence as a resource",
"""Baumgratz, Cramer y Plenio (2014) axiomatizaron la coherencia como recurso: fijada una base de referencia, los estados incoherentes son los diagonales, y las operaciones incoherentes son las que no pueden crear coherencia. Una medida válida es la norma l1, C_l1(ρ) = Σ_{i≠j} |ρ_ij|. Para un qubit de camino, C_l1 = 2|ρ₀₁| = V. Es decir, la visibilidad de Englert es la coherencia l1 del qubit de camino.
Esta identificación cierra un puente: el polo "onda" de la dualidad es un recurso con teoría propia, con monotonía bajo operaciones libres y con tasas de conversión. El polo "partícula" es la información clásica que una medición extrae, y extraerla consume coherencia. El diseñador administra un presupuesto, no una propiedad.""",
"""Baumgratz, Cramer and Plenio (2014) axiomatized coherence as a resource: given a reference basis, incoherent states are diagonal, and incoherent operations are those unable to create coherence. A valid measure is the l1 norm, C_l1(ρ) = Σ_{i≠j} |ρ_ij|. For a path qubit, C_l1 = 2|ρ₀₁| = V. Englert's visibility is the l1 coherence of the path qubit.
This identification closes a bridge: the "wave" pole of duality is a resource with its own theory, monotone under free operations and with conversion rates. The "particle" pole is the classical information a measurement extracts, and extracting it consumes coherence. The designer manages a budget, not a property.""",
("teo", "IDENTIDAD. Para un qubit de camino ρ, V = C_l1(ρ) = 2|ρ₀₁|. Así, la relación de dualidad es una restricción sobre un recurso cuantificable.",
 "IDENTITY. For a path qubit ρ, V = C_l1(ρ) = 2|ρ₀₁|. The duality relation is thus a constraint on a quantifiable resource.")),

(2, "Coherencia e interferencia en algoritmos",
 "Coherence and interference in algorithms",
"""Todo algoritmo cuántico con ventaja conocida puede leerse como una máquina de interferencia: prepara coherencia (Hadamard), la modula con una fase que depende del problema (oráculo) y la convierte en un sesgo de probabilidad (Hadamard o QFT inversa). En Deutsch–Jozsa, la coherencia del registro es necesaria para la ventaja, y su pérdida degrada la probabilidad de éxito de forma controlada (Hillery 2016). En Grover, cada iteración rota el estado un ángulo 2θ con sen θ = √(M/N). En la QFT, la información de fase se concentra en pocos estados de base.
Este capítulo fija la noción operativa de "modo onda" que la conversación de 2025 dejó vaga: es el intervalo del circuito entre la creación de coherencia y su conversión en sesgo. Medir dentro de ese intervalo tiene un precio calculable en visibilidad.""",
"""Every quantum algorithm with known advantage can be read as an interference machine: it prepares coherence (Hadamard), modulates it with a problem-dependent phase (oracle), and converts it into a probability bias (Hadamard or inverse QFT). In Deutsch–Jozsa, register coherence is necessary for the advantage, and losing it degrades success probability in a controlled way (Hillery 2016). In Grover, each iteration rotates the state by 2θ with sin θ = √(M/N). In the QFT, phase information concentrates onto few basis states.
This chapter fixes the operational notion of "wave mode" that the 2025 conversation left vague: it is the stretch of the circuit between the creation of coherence and its conversion into bias. Measuring inside that stretch has a computable price in visibility.""", None),

(2, "Principio de medición diferida: el colapso no agrega potencia de clase",
 "Deferred measurement: collapse adds no class power",
"""El principio de medición diferida (Nielsen y Chuang, §4.4) dice que toda medición intermedia cuyo resultado controla operaciones posteriores puede reemplazarse por compuertas controladas por el qubit sin medir, postergando la medición al final, y la distribución de salida no cambia. El costo son qubits que no pueden reutilizarse y una profundidad que puede crecer.
Consecuencia: BQP con medición intermedia y feed-forward clásico es igual a BQP. Ninguna "estrategia de colapso", por ingeniosa que sea, saca un problema fuera de BQP. Esta es la segunda refutación formal de 2025: "colapso dirigido ⇒ P = NP" exigiría un poder que la medición no tiene.
Lo que el principio no dice es que la medición sea inútil. Dice que su utilidad vive en otra coordenada: recursos a tamaño fijo. Ahí está la dimensión programable.""",
"""The deferred-measurement principle (Nielsen and Chuang, §4.4) states that any mid-circuit measurement whose outcome controls later operations can be replaced by gates controlled on the unmeasured qubit, postponing measurement to the end, and the output distribution does not change. The cost is qubits that cannot be reused, and possibly larger depth.
Consequence: BQP with mid-circuit measurement and classical feed-forward equals BQP. No "collapse strategy", however clever, takes a problem outside BQP. This is the second formal refutation of 2025: "directed collapse ⇒ P = NP" would require a power measurement does not have.
What the principle does not say is that measurement is useless. It says its usefulness lives on another coordinate: resources at fixed size. That is where the programmable dimension lives.""",
("teo", "PRINCIPIO. Medición intermedia + feed-forward ≡ compuertas controladas + medición final. Por lo tanto, BQP_{med} = BQP.",
 "PRINCIPLE. Mid-circuit measurement + feed-forward ≡ controlled gates + final measurement. Hence BQP_{meas} = BQP.")),

(2, "Lo que la medición sí compra: profundidad, ancillas y adaptatividad",
 "What measurement does buy: depth, ancillas and adaptivity",
"""La computación basada en medición de Raussendorf y Briegel (2001) muestra que una secuencia adaptativa de mediciones de un solo qubit sobre un estado de clúster es universal. Todo el procesamiento vive en la elección adaptativa de bases. Ahí, la medición deja de ser lectura y pasa a ser la computación misma, con la aleatoriedad corregida por feed-forward de Pauli.
Más recientemente se mostró que medición + operaciones locales + comunicación clásica (LOCC) preparan en profundidad constante estados con orden topológico o GHZ de largo alcance, que solo con unitarios locales exigirían profundidad que crece con el tamaño del sistema [Piroli, Styliaris, Cirac 2021; Tantivasadakarn et al. 2022]. La separación es real y es de recurso: misma clase, distinta profundidad.
Esta es la respuesta que la conversación de 2025 buscaba sin encontrarla. El colapso es una herramienta de diseño en un sentido técnico preciso: intercambia profundidad unitaria por aleatoriedad clásica corregible.""",
"""Raussendorf and Briegel's measurement-based computation (2001) shows that an adaptive sequence of single-qubit measurements on a cluster state is universal. All processing lives in the adaptive choice of bases. There, measurement stops being readout and becomes the computation itself, with its randomness corrected by Pauli feed-forward.
More recently it was shown that measurement + local operations + classical communication (LOCC) prepare, in constant depth, topologically ordered or long-range GHZ states that local unitaries alone would need depth growing with system size to reach [Piroli, Styliaris, Cirac 2021; Tantivasadakarn et al. 2022]. The separation is real and it is a resource separation: same class, different depth.
This is the answer the 2025 conversation was looking for without finding it. Collapse is a design tool in a precise technical sense: it trades unitary depth for correctable classical randomness.""",
("sol", "⬡ SOLUCIÓN 1 DE 5 — El colapso como herramienta, redefinido: medición + feed-forward = intercambio de profundidad unitaria por aleatoriedad clásica corregible. No cambia la clase de complejidad, cambia el costo.",
 "⬡ SOLUTION 1 OF 5 — Collapse as a tool, redefined: measurement + feed-forward = trading unitary depth for correctable classical randomness. It does not change the complexity class; it changes the cost.")),

(2, "Postselección: el techo del \"colapso dirigido\"",
 "Postselection: the ceiling of \"directed collapse\"",
"""Si el diseñador pudiera elegir el resultado de una medición (descartar las ramas no deseadas sin costo), tendría postselección. Aaronson (2005) demostró que PostBQP = PP, una clase que contiene a NP y que se cree mucho más grande que BQP. El "colapso dirigido" de 2025 era, sin decirlo, postselección gratuita.
El teorema funciona como frontera. La física no ofrece postselección gratuita: el costo de postseleccionar un evento de probabilidad q es repetir del orden de 1/q veces, o amplificar con el costo de Grover del Capítulo 13. Toda propuesta de "colapso inteligente" que dé ventajas exponenciales sobre NP está, implícitamente, suponiendo PostBQP físicamente realizable. El test de rechazo es mecánico: preguntar a qué precio se descartan las ramas.""",
"""If the designer could choose a measurement outcome (discard unwanted branches at no cost), they would have postselection. Aaronson (2005) proved PostBQP = PP, a class that contains NP and is believed to be much larger than BQP. The 2025 "directed collapse" was, without saying so, free postselection.
The theorem works as a boundary. Physics offers no free postselection: postselecting an event of probability q costs on the order of 1/q repetitions, or amplification at the Grover cost of Chapter 13. Any "smart collapse" proposal yielding exponential advantages on NP is implicitly assuming physically realizable PostBQP. The rejection test is mechanical: ask at what price the branches are discarded.""",
("teo", "TEOREMA (Aaronson 2005). PostBQP = PP. Corolario de diseño: colapso dirigido sin costo ⇒ PP ⊆ capacidad física ⇒ hipótesis física extraordinaria.",
 "THEOREM (Aaronson 2005). PostBQP = PP. Design corollary: cost-free directed collapse ⇒ PP ⊆ physical capability ⇒ extraordinary physical hypothesis.")),

(2, "Amplificación de amplitud y la cota BBBV",
 "Amplitude amplification and the BBBV bound",
"""La versión honesta del "colapso dirigido" existe y tiene nombre: amplificación de amplitud. Si un procedimiento produce el estado deseado con amplitud a, alrededor de π/(4a) iteraciones lo llevan a probabilidad cercana a 1. Es lo máximo que la unitariedad permite. Bennett, Bernstein, Brassard y Vazirani (1997) demostraron que cualquier algoritmo de búsqueda no estructurada requiere Ω(√N) consultas, así que la amplificación de Grover es óptima.
Ese es el precio exacto de dirigir un colapso: una ganancia cuadrática, nunca exponencial, sin estructura adicional. Las variantes de punto fijo y la amplificación oblivia refinan cuándo detenerse, pero no mejoran la escala. Una propuesta que promete más sin explotar estructura del problema contradice BBBV.""",
"""The honest version of "directed collapse" exists and has a name: amplitude amplification. If a procedure yields the desired state with amplitude a, about π/(4a) iterations bring it to probability near 1. That is the maximum unitarity allows. Bennett, Bernstein, Brassard and Vazirani (1997) proved that any unstructured search algorithm requires Ω(√N) queries, so Grover amplification is optimal.
That is the exact price of directing a collapse: a quadratic gain, never exponential, absent extra structure. Fixed-point and oblivious variants refine when to stop, but do not improve the scaling. A proposal promising more without exploiting problem structure contradicts BBBV.""",
("sol", "⬡ SOLUCIÓN 2 DE 5 — El colapso dirigido honesto es la amplificación de amplitud: costo Θ(1/a) iteraciones, óptimo por BBBV. El techo de cualquier \"colapso inteligente\" sin estructura es cuadrático.",
 "⬡ SOLUTION 2 OF 5 — Honest directed collapse is amplitude amplification: cost Θ(1/a) iterations, optimal by BBBV. The ceiling of any structure-free \"smart collapse\" is quadratic.")),

(2, "Holevo y el procesamiento de datos: la información no se crea",
 "Holevo and data processing: information is not created",
"""La cota de Holevo (1973) limita la información clásica accesible desde un ensamble cuántico {p_i, ρ_i}: I(X:Y) ≤ χ = S(Σ p_i ρ_i) − Σ p_i S(ρ_i) ≤ log₂ d. Con n qubits no se pueden extraer más de n bits clásicos, por ingenioso que sea el diseño de la medición. La desigualdad de procesamiento de datos agrega que ninguna operación posterior aumenta la información mutua con la fuente.
Esto refuta el "Axioma de Emergencia" de 2025, I(Ψ_final) > I(Ψ_inicial). Lo que una medición produce es aleatoriedad, que es entropía nueva, pero no información sobre el problema. Confundir ambas fue el error conceptual central. El diseñador puede elegir qué n bits extrae. No puede extraer n + 1.""",
"""The Holevo bound (1973) limits the classical information accessible from a quantum ensemble {p_i, ρ_i}: I(X:Y) ≤ χ = S(Σ p_i ρ_i) − Σ p_i S(ρ_i) ≤ log₂ d. From n qubits no more than n classical bits can be extracted, however clever the measurement design. The data-processing inequality adds that no later operation increases mutual information with the source.
This refutes the 2025 "Axiom of Emergence", I(Ψ_final) > I(Ψ_initial). What a measurement produces is randomness, which is new entropy, but not information about the problem. Conflating the two was the central conceptual error. The designer can choose which n bits to extract. They cannot extract n + 1.""",
("teo", "TEOREMA (Holevo 1973). I(X:Y) ≤ χ ≤ log₂ d. Aleatoriedad producida ≠ información adquirida.",
 "THEOREM (Holevo 1973). I(X:Y) ≤ χ ≤ log₂ d. Randomness produced ≠ information acquired.")),

(2, "Efecto Zeno: la medición como control",
 "The Zeno effect: measurement as control",
"""Misra y Sudarshan (1977) mostraron que mediciones suficientemente frecuentes congelan la evolución de un sistema: con N mediciones proyectivas en un tiempo t, la probabilidad de supervivencia tiende a 1 cuando N → ∞, porque la evolución es cuadrática en tiempos cortos. Si en lugar de medir siempre en la misma base se rota la base de un paso al siguiente, el estado se arrastra por una trayectoria elegida ("Zeno dragging").
Es, literalmente, controlar un sistema midiéndolo. Y no viola nada: el costo es que el estado queda confinado a un subespacio y no puede desarrollar interferencia fuera de él. El efecto Zeno es el extremo "partícula" del control. Medir mucho fija, medir poco deja interferir. Entre ambos extremos hay una tasa crítica, y su versión de muchos cuerpos es el núcleo empírico de esta tesis.""",
"""Misra and Sudarshan (1977) showed that sufficiently frequent measurements freeze a system's evolution: with N projective measurements in time t, survival probability tends to 1 as N → ∞, because short-time evolution is quadratic. If instead of always measuring in the same basis the basis is rotated from step to step, the state is dragged along a chosen trajectory ("Zeno dragging").
This is, literally, controlling a system by measuring it. And it violates nothing: the cost is that the state stays confined to a subspace and cannot develop interference outside it. The Zeno effect is the "particle" extreme of control. Measuring a lot pins, measuring little lets it interfere. Between the two extremes there is a critical rate, and its many-body version is the empirical core of this thesis.""", None),

(2, "El Trilema de la Medición Programable (TMP-FNBR)",
 "The Programmable Measurement Trilemma (PMT-FNBR)",
"""Se postulan tres propiedades deseables para un circuito dinámico de n qubits.
(A) Densidad ondulatoria s = S_{n/2}/(n/2) ∈ [0,1]: entropía de entrelazamiento de media cadena normalizada por su máximo. Mide la capacidad de interferencia extensiva.
(B) Tasa corpuscular p ∈ [0,1]: probabilidad de medir cada qubit en cada capa. Mide la información clásica extraída por capa (p·n bits como máximo, por Holevo).
(C) Escala n: número de qubits.
Forma funcional (CONJETURA): s(p; n)·p ≤ κ(n), con κ(n) → κ_∞ cuando n → ∞.
Por qué un producto: el diseñador quiere s y p grandes a la vez, y el producto se anula en ambos extremos. Con p = 0 no se extrae nada. Con p > p_c, s → 0 en el límite termodinámico. Una suma no captaría esa exclusión, porque permitiría compensar un s nulo con un p grande. Por qué κ depende de n: en tamaño finito, s no cae a cero de golpe, así que la cota se ablanda.
Ruta de estimación de κ: simular circuitos de Clifford aleatorios monitoreados, medir s(p) para n creciente, tomar el máximo de p·s(p) y extrapolar en n (Capítulos 19–21). Tres corrientes colisionan: complejidad (medición diferida), teoría de recursos (coherencia) y física estadística (transiciones inducidas por medición).""",
"""Three desirable properties are posited for an n-qubit dynamic circuit.
(A) Wave density s = S_{n/2}/(n/2) ∈ [0,1]: half-chain entanglement entropy normalized by its maximum. It measures extensive interference capacity.
(B) Particle rate p ∈ [0,1]: probability of measuring each qubit at each layer. It measures classical information extracted per layer (at most p·n bits, by Holevo).
(C) Scale n: number of qubits.
Functional form (CONJECTURE): s(p; n)·p ≤ κ(n), with κ(n) → κ_∞ as n → ∞.
Why a product: the designer wants both s and p large, and the product vanishes at both extremes. At p = 0 nothing is extracted. For p > p_c, s → 0 in the thermodynamic limit. A sum would not capture this exclusion, since it would let a large p compensate a null s. Why κ depends on n: at finite size, s does not drop to zero abruptly, so the bound softens.
Estimation route for κ: simulate monitored random Clifford circuits, measure s(p) for growing n, take the maximum of p·s(p) and extrapolate in n (Chapters 19–21). Three currents collide: complexity (deferred measurement), resource theory (coherence) and statistical physics (measurement-induced transitions).""",
("teo", "TMP-FNBR (CONJETURA). s(p;n)·p ≤ κ(n), κ(n) → κ_∞ < p_c. Refutación: un circuito monitoreado de Clifford brickwork con p·s(p) > κ_∞ + 3σ estable en n.",
 "PMT-FNBR (CONJECTURE). s(p;n)·p ≤ κ(n), κ(n) → κ_∞ < p_c. Refutation: a monitored Clifford brickwork circuit with p·s(p) > κ_∞ + 3σ, stable in n.")),

# ---------------- MOVIMIENTO III ----------------
(3, "Circuitos monitoreados: la transición inducida por medición",
 "Monitored circuits: the measurement-induced transition",
"""Un circuito monitoreado alterna capas de compuertas unitarias aleatorias de dos qubits con mediciones de un solo qubit hechas con probabilidad p. Li, Chen y Fisher (2018) y Skinner, Ruhman y Nahum (2019) mostraron que existe una tasa crítica p_c. Por debajo, la entropía de entrelazamiento de una región crece con su volumen. Por encima, crece solo con su frontera (ley de área). Gullans y Huse (2020) reinterpretaron la fase de volumen como una fase de corrección de errores dinámica: el circuito codifica información de manera que las mediciones no la destruyen.
Esta es la versión de muchos cuerpos de la dualidad. El régimen p < p_c es el régimen ondulatorio del circuito (interferencia extensiva protegida). El régimen p > p_c es el corpuscular (estado localizado por la información extraída). La "dualidad" de la pregunta original resulta ser, a escala, una transición de fase con un punto crítico.""",
"""A monitored circuit alternates layers of random two-qubit unitaries with single-qubit measurements made with probability p. Li, Chen and Fisher (2018) and Skinner, Ruhman and Nahum (2019) showed there is a critical rate p_c. Below it, the entanglement entropy of a region grows with its volume. Above it, it grows only with its boundary (area law). Gullans and Huse (2020) reinterpreted the volume phase as a dynamical error-correcting phase: the circuit encodes information so that measurements do not destroy it.
This is the many-body version of duality. The p < p_c regime is the circuit's wave regime (protected extensive interference). The p > p_c regime is the particle regime (state localized by extracted information). The "duality" of the original question turns out to be, at scale, a phase transition with a critical point.""",
("sol", "⬡ SOLUCIÓN 3 DE 5 — Identificar onda y partícula en un circuito: medir s = S_{n/2}/(n/2). Si s es estable en n, el circuito opera en régimen ondulatorio (p < p_c). Si s cae con n, opera en régimen corpuscular.",
 "⬡ SOLUTION 3 OF 5 — Identifying wave and particle in a circuit: measure s = S_{n/2}/(n/2). If s is stable in n, the circuit runs in the wave regime (p < p_c). If s falls with n, it runs in the particle regime.")),

(3, "Simulación de estabilizadores: por qué alcanza hardware doméstico",
 "Stabilizer simulation: why commodity hardware suffices",
"""Simular un estado general de n qubits exige 2ⁿ amplitudes complejas. Con 32 GiB de RAM y 16 bytes por amplitud, el techo práctico ronda los 30 qubits (ESTIMACIÓN: 2³⁰·16 B = 16 GiB). Eso no alcanza para estudiar una transición de fase, que exige extrapolar en n.
El teorema de Gottesman–Knill permite otra ruta: los circuitos de Clifford con mediciones de Pauli se simulan en tiempo polinomial mediante tableaux binarios [Aaronson y Gottesman 2004]. Stim [Gidney 2021] implementa esto de forma eficiente. La entropía de entrelazamiento de una región A se obtiene como S_A = rango_GF(2)(G|_A) − |A|, donde G|_A son los generadores estabilizadores restringidos a A.
Lo que la conversación de 2025 vendía como "arquitectura cuántica para el Ryzen" se reduce a esto, y esto sí funciona: con un CPU de escritorio se estudian transiciones de 64 a varios cientos de qubits. La restricción es de clase de circuito (Clifford), no de hardware.""",
"""Simulating a general n-qubit state requires 2ⁿ complex amplitudes. With 32 GiB RAM and 16 bytes per amplitude, the practical ceiling is around 30 qubits (ESTIMATE: 2³⁰·16 B = 16 GiB). That is not enough to study a phase transition, which requires extrapolating in n.
The Gottesman–Knill theorem offers another route: Clifford circuits with Pauli measurements are simulable in polynomial time using binary tableaux [Aaronson and Gottesman 2004]. Stim [Gidney 2021] implements this efficiently. The entanglement entropy of region A is S_A = rank_GF(2)(G|_A) − |A|, where G|_A are the stabilizer generators restricted to A.
What the 2025 conversation sold as "quantum architecture for the Ryzen" reduces to this, and this does work: a desktop CPU can study transitions from 64 to several hundred qubits. The restriction is on circuit class (Clifford), not on hardware.""", None),

(3, "Diseño del experimento",
 "Experimental design",
"""Arquitectura: brickwork en una cadena abierta de n qubits. En la capa t se aplican Cliffords aleatorios uniformes de dos qubits sobre los pares (a, a+1), con a ≡ t (mod 2). Después, cada qubit se mide en Z con probabilidad p. Estado inicial |0⟩^⊗n. Profundidad 2n capas. Una verificación con 4n capas (n = 32, 64, 128; p = 0,06 y 0,09) cambia s entre −3,4 % y +6,5 % para n = 32 y hasta ±2,7 % para n ≥ 64, con signos mixtos: no hay subsaturación sistemática (incertidumbre sistemática de pocos por ciento).
Observable: s = S_{n/2}/(n/2), calculado con la fórmula de rango GF(2) del Capítulo 18. Barrido: p ∈ {0, 0,03, …, 0,39}, n ∈ {16, 32, 64, 128}, 200 realizaciones independientes por punto, más un barrido fino p ∈ {0,05, …, 0,12} con paso 0,01, semilla fija 20261203 (reproducible: los Cliffords y las mediciones se derivan de la semilla). Una corrida preliminar con 24 muestras y n ≤ 64 se conserva en el repositorio.
Qué refutaría la hipótesis del capítulo 17 en este set-up: que s(p) fuera independiente de n para todo p, es decir, que no hubiera transición, o que el colapso de s ocurriera fuera del intervalo [0,10, 0,22] que contiene los valores publicados para Clifford brickwork (p_c ≈ 0,16, V-MEDIA, [Gullans y Huse 2020; Li, Chen, Fisher 2019]).""",
"""Architecture: brickwork on an open chain of n qubits. At layer t, uniform random two-qubit Cliffords are applied on pairs (a, a+1) with a ≡ t (mod 2). Then each qubit is measured in Z with probability p. Initial state |0⟩^⊗n. Depth 2n layers. A check with 4n layers (n = 32, 64, 128; p = 0.06 and 0.09) changes s by −3.4 % to +6.5 % at n = 32 and at most ±2.7 % for n ≥ 64, with mixed signs: no systematic under-saturation (a few-percent systematic uncertainty).
Observable: s = S_{n/2}/(n/2), computed with Chapter 18's GF(2) rank formula. Sweep: p ∈ {0, 0.03, …, 0.39}, n ∈ {16, 32, 64, 128}, 200 independent realizations per point, plus a fine sweep p ∈ {0.05, …, 0.12} with step 0.01, fixed seed 20261203 (reproducible: Cliffords and measurements derive from the seed). A preliminary run with 24 samples and n ≤ 64 is kept in the repository.
What would refute Chapter 17's hypothesis in this set-up: s(p) independent of n for all p, meaning no transition, or the collapse of s happening outside the interval [0.10, 0.22] that contains the published values for Clifford brickwork (p_c ≈ 0.16, V-MEDIA, [Gullans and Huse 2020; Li, Chen, Fisher 2019]).""", None),

(3, "Resultados propios: la curva s(p)",
 "Own results: the s(p) curve",
"""[FIGURA 1] Resultados (ESTIMACIÓN, simulación propia, 200 muestras por punto, n = 16, 32, 64, 128). s decrece al crecer n para todo p > 0: el cociente s(2n)/s(n) es 0,93–0,96 en p = 0,06, ≈ 0,9 en p = 0,09, 0,78–0,88 en p = 0,12, 0,61–0,70 en p = 0,15 y 0,49–0,60 en p = 0,18. Por debajo de p ≈ 0,09 la caída es lenta y casi constante, y no se resuelve la meseta esperada de una fase de volumen en el límite termodinámico (s(0,09) = 0,355 / 0,323 / 0,296 / 0,268): o bien las correcciones de tamaño finito son grandes hasta n = 128, o la meseta aparece a tamaños mayores. Por encima de p ≈ 0,12 la caída se acelera: s(0,15) = 0,202 / 0,141 / 0,097 / 0,059 y s(0,18) = 0,156 / 0,093 / 0,053 / 0,026 para n = 16, 32, 64, 128. Es la tendencia hacia la ley de área.
Lectura: el cambio cualitativo de comportamiento ocurre entre p ≈ 0,12 y 0,18, compatible con p_c ≈ 0,16 publicado (0,1593(5) en Gullans y Huse, con bordes periódicos). La hipótesis sobrevive a su test de refutación, aunque de forma débil. No se estima ni se contrasta p_c, y no se afirma una fase de volumen con estos datos solos: un análisis de colapso por tamaño finito (finite-size scaling) necesita más tamaños y muestras. Eso queda en la SENTINEL.
Lo nuevo no es p_c, que ya era conocido. Lo nuevo es usar estos datos para acotar κ.""",
"""[FIGURE 1] Results (ESTIMATE, own simulation, 200 samples per point, n = 16, 32, 64, 128). s decreases with n for every p > 0: the ratio s(2n)/s(n) is 0.93–0.96 at p = 0.06, ≈ 0.9 at p = 0.09, 0.78–0.88 at p = 0.12, 0.61–0.70 at p = 0.15 and 0.49–0.60 at p = 0.18. Below p ≈ 0.09 the decrease is slow and nearly constant, and the plateau expected of a volume-law phase in the thermodynamic limit is not resolved (s(0.09) = 0.355 / 0.323 / 0.296 / 0.268): either finite-size corrections are large up to n = 128, or the plateau appears at larger sizes. Above p ≈ 0.12 the decrease accelerates: s(0.15) = 0.202 / 0.141 / 0.097 / 0.059 and s(0.18) = 0.156 / 0.093 / 0.053 / 0.026 for n = 16, 32, 64, 128. This is the trend toward the area law.
Reading: the qualitative change of behaviour occurs between p ≈ 0.12 and 0.18, compatible with the published p_c ≈ 0.16 (0.1593(5) in Gullans and Huse, with periodic boundaries). The hypothesis survives its refutation test, though only weakly. p_c is neither estimated nor tested, and no volume-law phase is claimed from these data alone: a finite-size scaling collapse needs more sizes and samples. That stays in the SENTINEL.
What is new is not p_c, which was already known. What is new is using these data to bound κ.""", "FIG"),

(3, "Primera estimación de κ",
 "First estimate of κ",
"""Se define κ(n) = max_p p·s(p; n) sobre la grilla simulada. Resultados (ESTIMACIÓN, 200 muestras): en la grilla fina (paso 0,01), κ(16) = 0,0339, κ(32) = 0,0302, κ(64) = 0,0271 y κ(128) = 0,0254; en la grilla gruesa (paso 0,03), 0,0319, 0,0291, 0,0267 y 0,0252. El máximo se alcanza en p* = 0,11, 0,08, 0,08 y 0,07 (grilla fina), es decir, alrededor de la mitad de p_c, con deriva hacia valores menores al crecer n.
Interpretación de diseño: si un algoritmo dinámico necesita a la vez interferencia extensiva y extracción clásica por capa (por ejemplo, un decodificador que lee síndromes mientras computa), el punto óptimo no está cerca del umbral. Está alrededor de p_c/2. Operar cerca de p_c para "extraer más" no conviene: el producto ya está cayendo y las fluctuaciones crecen.
Estatus epistémico: κ(128) = 0,0254 es una ESTIMACIÓN con grilla fina de paso 0,01 (error de discretización en p* de ±0,005) y una incertidumbre sistemática de pocos por ciento por la saturación en profundidad. κ(n) baja de forma estadísticamente significativa entre tamaños consecutivos (4σ, 6σ y 6σ en la grilla fina; bootstrap paramétrico), pero los escalones se achican (0,0037; 0,0031; 0,0016): no se extrapola ningún κ_∞, y como s(p; n) todavía deriva con n a p pequeño, un κ_∞ por debajo de 0,025 es plausible.""",
"""Define κ(n) = max_p p·s(p; n) over the simulated grid. Results (ESTIMATE, 200 samples): on the fine grid (step 0.01), κ(16) = 0.0339, κ(32) = 0.0302, κ(64) = 0.0271 and κ(128) = 0.0254; on the coarse grid (step 0.03), 0.0319, 0.0291, 0.0267 and 0.0252. The maximum is reached at p* = 0.11, 0.08, 0.08 and 0.07 (fine grid), i.e. around half of p_c, drifting to smaller values as n grows.
Design reading: if a dynamic algorithm needs both extensive interference and per-layer classical extraction (for example, a decoder reading syndromes while computing), the optimum is not near the threshold. It sits around p_c/2. Operating near p_c "to extract more" does not pay: the product is already falling and fluctuations grow.
Epistemic status: κ(128) = 0.0254 is an ESTIMATE with fine grid step 0.01 (discretization error in p* of ±0.005) and a few-percent systematic uncertainty from depth saturation. κ(n) falls statistically significantly between consecutive sizes (4σ, 6σ and 6σ on the fine grid; parametric bootstrap), but the steps shrink (0.0037; 0.0031; 0.0016): no κ_∞ is extrapolated, and since s(p; n) still drifts with n at small p, a κ_∞ below 0.025 is plausible.""",
("sol", "⬡ SOLUCIÓN 4 DE 5 — Regla de diseño FNBR: en circuitos dinámicos que deben interferir y extraer a la vez, operar en p* ≈ p_c/2. Primera estimación para Clifford brickwork: κ(128) ≈ 0,025 (κ(n) todavía baja con n).",
 "⬡ SOLUTION 4 OF 5 — FNBR design rule: in dynamic circuits that must interfere and extract at once, operate at p* ≈ p_c/2. First estimate for Clifford brickwork: κ(128) ≈ 0.025 (κ(n) still falling with n).")),

(3, "Un medidor de dualidad para circuitos",
 "A duality meter for circuits",
"""El Capítulo 3 da la dualidad de un qubit y el Capítulo 17 la de una cadena. Falta un instrumento intermedio que un diseñador pueda aplicar a un qubit dentro de un circuito real. Se propone el índice local (D_i, V_i). V_i = C_l1(ρ_i) es la coherencia del qubit i en la base computacional. D_i es la distinguibilidad entre los estados del resto del sistema condicionados a i = 0 e i = 1, es decir, la distancia de traza ½‖ρ_{R|0} − ρ_{R|1}‖₁.
Para el estado global puro vale D_i² + V_i² ≤ 1, como caso particular de Englert con el resto del circuito como detector. Diagnóstico: un qubit con V_i ≈ 0 y D_i ≈ 1 ya fue "medido" por su entorno en el circuito, así que medirlo explícitamente no cuesta nada. Uno con V_i alto todavía porta interferencia útil, y medirlo la destruye. Esta es la regla operativa que la pregunta de 2025 pedía: identificar qué es onda y qué es partícula en el circuito antes de decidir dónde colapsar.""",
"""Chapter 3 gives the duality of one qubit and Chapter 17 that of a chain. A middle instrument is missing that a designer can apply to a qubit inside a real circuit. We propose the local index (D_i, V_i). V_i = C_l1(ρ_i) is qubit i's coherence in the computational basis. D_i is the distinguishability between the states of the rest of the system conditioned on i = 0 and i = 1, i.e. the trace distance ½‖ρ_{R|0} − ρ_{R|1}‖₁.
For a pure global state D_i² + V_i² ≤ 1 holds, as a special case of Englert with the rest of the circuit as detector. Diagnosis: a qubit with V_i ≈ 0 and D_i ≈ 1 has already been "measured" by its environment in the circuit, so measuring it explicitly costs nothing. One with high V_i still carries useful interference, and measuring it destroys it. This is the operational rule the 2025 question was asking for: identify what is wave and what is particle in the circuit before deciding where to collapse.""",
("sol", "⬡ SOLUCIÓN 5 DE 5 — Medidor (D_i, V_i): medir primero los qubits con D_i ≈ 1 (costo cero en interferencia) y nunca los de V_i alto antes de su conversión en sesgo.",
 "⬡ SOLUTION 5 OF 5 — The (D_i, V_i) meter: measure first the qubits with D_i ≈ 1 (zero interference cost), and never those with high V_i before their conversion into bias.")),

(3, "Geometría riemanniana del espacio de estados",
 "Riemannian geometry of state space",
"""La conversación de 2025 invocó el "descenso de gradiente riemanniano" sin la métrica correcta. El espacio de estados puros es el espacio proyectivo complejo CP^{d−1}, con la métrica de Fubini–Study ds² = ⟨dψ|dψ⟩ − |⟨ψ|dψ⟩|². Para estados mixtos, la extensión natural es la métrica de Bures. Stokes, Izaac, Killoran y Carleo (2020) mostraron que el gradiente natural cuántico, θ ← θ − η g⁺∇L con g el tensor de Fubini–Study (la parte real del tensor geométrico cuántico), acelera la optimización variacional al respetar la geometría intrínseca.
El vínculo con la dualidad es directo: medir proyecta sobre el espacio clásico de distribuciones, cuya geometría natural es la de Fisher–Rao. Cada medición es entonces un cambio de variedad: de Fubini–Study (donde vive la interferencia) a Fisher–Rao (donde vive la estadística). Diseñar el colapso es elegir cuándo saltar de una variedad a la otra.""",
"""The 2025 conversation invoked "Riemannian gradient descent" without the right metric. The space of pure states is complex projective space CP^{d−1}, with the Fubini–Study metric ds² = ⟨dψ|dψ⟩ − |⟨ψ|dψ⟩|². For mixed states the natural extension is the Bures metric. Stokes, Izaac, Killoran and Carleo (2020) showed that the quantum natural gradient, θ ← θ − η g⁺∇L with g the Fubini–Study tensor (the real part of the quantum geometric tensor), speeds up variational optimization by respecting the intrinsic geometry.
The link to duality is direct: measuring projects onto the classical space of distributions, whose natural geometry is Fisher–Rao. Each measurement is then a change of manifold: from Fubini–Study (where interference lives) to Fisher–Rao (where statistics lives). Designing collapse is choosing when to jump from one manifold to the other.""", None),

(3, "Protocolo de refutación de las proposiciones FNBR",
 "Refutation protocol for the FNBR propositions",
"""P1-FNBR (reducibilidad): toda ventaja atribuida al "control del colapso" sin postselección es una ventaja de recursos y no de clase. Se refutaría con un problema que BQP con medición intermedia resuelva y BQP no, lo cual contradice un teorema. Se mantiene como corolario y no como hipótesis.
P2-FNBR (frontera abrupta): un algoritmo que requiere entrelazamiento extensivo pierde su probabilidad de éxito de forma abrupta, y no gradual, al cruzar p_c. Test: insertar ruido de medición con tasa p en un circuito QFT de Clifford+T de n qubits y medir la fidelidad de salida contra p para n creciente. Se refuta si la pendiente máxima de la fidelidad no crece con n.
P3-FNBR (TMP): s·p ≤ κ(n), con κ(128) ≈ 0,025 para Clifford brickwork (κ(n) baja de forma significativa y los escalones se achican). Se refuta con p·s > κ(128) + 3σ estable en n ≥ 256.
P4-FNBR (medidor): medir primero los qubits con D_i ≈ 1 reduce la pérdida de éxito respecto de un orden aleatorio. Test: benchmark de orden de medición en circuitos dinámicos de 20 a 30 qubits con vector de estado. Se refuta si la ventaja media es nula dentro del error.""",
"""P1-FNBR (reducibility): any advantage attributed to "collapse control" without postselection is a resource advantage, not a class advantage. It would be refuted by a problem that BQP with mid-circuit measurement solves and BQP does not, which contradicts a theorem. It stands as a corollary, not a hypothesis.
P2-FNBR (abrupt boundary): an algorithm requiring extensive entanglement loses success probability abruptly, not gradually, when crossing p_c. Test: insert measurement noise at rate p into an n-qubit Clifford+T QFT circuit and measure output fidelity versus p for growing n. Refuted if the maximal fidelity slope does not grow with n.
P3-FNBR (PMT): s·p ≤ κ(n), with κ(128) ≈ 0.025 for Clifford brickwork (κ(n) falls significantly and the steps shrink). Refuted by p·s > κ(128) + 3σ, stable for n ≥ 256.
P4-FNBR (meter): measuring D_i ≈ 1 qubits first reduces success loss compared with a random order. Test: measurement-order benchmark on 20–30-qubit dynamic circuits with state vectors. Refuted if the mean advantage is zero within error.""", None),

# ---------------- MOVIMIENTO IV ----------------
(4, "Aplicación 1: GHZ en profundidad constante",
 "Application 1: GHZ in constant depth",
"""Un estado GHZ de n qubits, (|0…0⟩ + |1…1⟩)/√2, requiere profundidad Ω(log n) con compuertas unitarias de dos qubits y conectividad arbitraria, y Ω(n) en una cadena con compuertas locales. Con medición la profundidad baja a constante: se preparan pares de Bell, se miden las paridades de Z entre vecinos (una capa de CNOT hacia ancillas más una medición) y se aplica una corrección de Pauli X determinada por el resultado (feed-forward clásico).
La aleatoriedad del colapso no se elige, pero sí se corrige, y eso basta. Es la aplicación paradigmática de la Solución 1. El diseñador no controla el resultado: controla un esquema en el que todos los resultados son igualmente útiles después de la corrección. Esa es la forma correcta de "programar el colapso".""",
"""An n-qubit GHZ state (|0…0⟩ + |1…1⟩)/√2 requires depth Ω(log n) with two-qubit unitaries and arbitrary connectivity, and Ω(n) on a chain with local gates. With measurement the depth drops to constant: Bell pairs are prepared, Z-parities between neighbours are measured (one CNOT layer into ancillas plus a measurement), and a Pauli X correction fixed by the outcome is applied (classical feed-forward).
The randomness of collapse is not chosen, but it is corrected, and that suffices. This is the paradigmatic application of Solution 1. The designer does not control the outcome: they control a scheme in which every outcome is equally useful after correction. That is the correct form of "programming collapse".""", None),

(4, "Aplicación 2: la medición de síndrome como colapso útil",
 "Application 2: syndrome measurement as useful collapse",
"""En un código estabilizador, medir los estabilizadores revela el error sin revelar la información lógica: los síndromes conmutan con los operadores lógicos. Es el caso límite del medidor (D_i, V_i): las ancillas de síndrome tienen D ≈ 1 respecto del error y D = 0 respecto del qubit lógico.
La corrección de errores es la prueba más fuerte de que medir con frecuencia no está reñido con preservar la coherencia, siempre que se mida lo correcto. Gullans y Huse identifican la fase de volumen de los circuitos monitoreados como una fase en la que el circuito se autocorrige. La transición en p_c es, en esa lectura, un umbral de corrección de errores aleatorio. El diseñador que mide síndromes opera en el régimen ondulatorio de la información lógica y en el corpuscular de la información de error, a la vez.""",
"""In a stabilizer code, measuring the stabilizers reveals the error without revealing the logical information: syndromes commute with the logical operators. This is the limiting case of the (D_i, V_i) meter: syndrome ancillas have D ≈ 1 with respect to the error and D = 0 with respect to the logical qubit.
Error correction is the strongest proof that frequent measurement is compatible with preserving coherence, as long as the right thing is measured. Gullans and Huse identify the volume phase of monitored circuits as a phase in which the circuit self-corrects. The transition at p_c is, in that reading, a random error-correction threshold. A designer measuring syndromes operates in the wave regime for logical information and in the particle regime for error information, at the same time.""", None),

(4, "Aplicación 3: algoritmos variacionales y mesetas estériles",
 "Application 3: variational algorithms and barren plateaus",
"""En algoritmos variacionales profundos y aleatorios, los gradientes de la función de costo decaen exponencialmente con n (mesetas estériles, McClean et al. 2018). La causa es que el ansatz explora un estado demasiado entrelazado, cercano a un 2-diseño. La tesis propone leerlo como un exceso de régimen ondulatorio: s ≈ 1 en toda la evolución.
Se conjetura que introducir mediciones intermedias con tasa p controlada, en p < p_c pero no nula, podría acotar el entrelazamiento y moderar las mesetas, a costa de un sesgo en el estimador. Es una CONJETURA ESPECULATIVA de este trabajo, sin evidencia propia todavía. Su test es directo con vector de estado: comparar la varianza del gradiente en función de p para n = 10 a 20. Se registra en la agenda (Capítulo 35) y en la SENTINEL.""",
"""In deep random variational algorithms, cost-function gradients decay exponentially with n (barren plateaus, McClean et al. 2018). The cause is that the ansatz explores an overly entangled state, close to a 2-design. The thesis proposes reading this as an excess of wave regime: s ≈ 1 throughout the evolution.
We conjecture that inserting mid-circuit measurements at controlled rate p, with p < p_c but nonzero, could bound entanglement and soften the plateaus, at the cost of estimator bias. This is a SPECULATIVE CONJECTURE of this work, with no own evidence yet. Its test is direct with state vectors: compare gradient variance as a function of p for n = 10 to 20. It is recorded in the agenda (Chapter 35) and in the SENTINEL.""", None),

(4, "Aplicación 4: p_c como parámetro de compilación",
 "Application 4: p_c as a compilation parameter",
"""Los compiladores de circuitos dinámicos deciden dónde insertar mediciones intermedias para reutilizar qubits (qubit reuse). Hoy optimizan el conteo de qubits y la profundidad. La tesis propone una tercera restricción: la tasa efectiva de medición por capa en las regiones del circuito que deben mantener entrelazamiento extensivo no debería acercarse a p_c, y su valor objetivo es p* ≈ p_c/2 cuando también se necesita extraer información.
Esto no reemplaza el análisis exacto del circuito concreto, ya que p_c depende de la arquitectura y del conjunto de compuertas, y 0,16 vale para Clifford brickwork. Sí aporta una heurística de primer orden, falsable y barata de calcular. Es la traducción a ingeniería de la TMP-FNBR.""",
"""Dynamic-circuit compilers decide where to insert mid-circuit measurements to reuse qubits (qubit reuse). Today they optimize qubit count and depth. The thesis proposes a third constraint: the effective per-layer measurement rate in circuit regions that must sustain extensive entanglement should not approach p_c, and its target value is p* ≈ p_c/2 when information extraction is also needed.
This does not replace exact analysis of the concrete circuit, since p_c depends on the architecture and gate set, and 0.16 holds for Clifford brickwork. It does provide a first-order heuristic that is falsifiable and cheap to compute. It is the engineering translation of PMT-FNBR.""", None),

(4, "Riemann I: los ceros de ζ y las cotas de proporción",
 "Riemann I: the zeros of ζ and proportion bounds",
"""La hipótesis de Riemann afirma que todos los ceros no triviales de ζ(s) tienen parte real ½. La historia de las cotas sobre la proporción de ceros que están en la línea crítica es una historia de recursos acotados, como la de esta tesis. Selberg (1942) probó una proporción positiva. Levinson (1974) llegó a más de un tercio y Conrey (1989) a más de dos quintos. Pratt, Robles, Zaharescu y Zeindler (2020) superaron cinco doceavos (≈ 41,7%).
En agosto de 2026, Anthropic informó que una versión de investigación de Claude elevó esa proporción a 67,2%, revisada por Conrey y Goldston, y aclaró que no esperaba que la técnica llevara a una prueba de RH (V-ALTA, fuente: anthropic.com/research/riemann-zeta).
El morfismo con la tesis es estructural: una cota de proporción es una relación de tipo A ≤ κ cuyo κ se mejora con técnica, igual que κ en la TMP.""",
"""The Riemann hypothesis states that all nontrivial zeros of ζ(s) have real part ½. The history of bounds on the proportion of zeros lying on the critical line is a history of bounded resources, like this thesis. Selberg (1942) proved a positive proportion. Levinson (1974) reached more than a third and Conrey (1989) more than two fifths. Pratt, Robles, Zaharescu and Zeindler (2020) passed five twelfths (≈ 41.7%).
In August 2026, Anthropic reported that a research version of Claude raised that proportion to 67.2%, reviewed by Conrey and Goldston, and stated it did not expect the technique to lead to a proof of RH (V-ALTA, source: anthropic.com/research/riemann-zeta).
The morphism with the thesis is structural: a proportion bound is a relation of type A ≤ κ whose κ is improved by technique, just like κ in the PMT.""", None),

(4, "Riemann II: Hilbert–Pólya y la conexión cuántica",
 "Riemann II: Hilbert–Pólya and the quantum connection",
"""La conjetura de Hilbert–Pólya propone que los ceros de ζ corresponden a los autovalores de un operador autoadjunto. Si existiera, los ceros serían reales por construcción (en la variable t con s = ½ + it). Montgomery (1973) y Odlyzko (1987) mostraron que las separaciones entre ceros siguen la estadística GUE de matrices aleatorias, la misma de los niveles de energía de sistemas cuánticos caóticos sin simetría de inversión temporal. Berry y Keating (1999) propusieron el Hamiltoniano clásico H = xp como candidato semiclásico. Bender, Brody y Müller (2017) propusieron un operador no hermítico cuya autoadjunción no quedó establecida.
Para esta tesis, la lección es de método. La conexión cuántica con ζ es, hasta hoy, un isomorfismo estadístico (Grado II) y no una identidad ontológica (Grado III). La estadística de los ceros se parece a la de un sistema cuántico, pero ningún sistema físico conocido tiene a los ceros como espectro.""",
"""The Hilbert–Pólya conjecture proposes that the zeros of ζ correspond to the eigenvalues of a self-adjoint operator. If one existed, the zeros would be real by construction (in the variable t with s = ½ + it). Montgomery (1973) and Odlyzko (1987) showed that spacings between zeros follow the GUE random-matrix statistics, the same as energy levels of chaotic quantum systems without time-reversal symmetry. Berry and Keating (1999) proposed the classical Hamiltonian H = xp as a semiclassical candidate. Bender, Brody and Müller (2017) proposed a non-Hermitian operator whose self-adjointness was not established.
For this thesis the lesson is one of method. The quantum connection to ζ is, so far, a statistical isomorphism (Grade II), not an ontological identity (Grade III). The zeros' statistics look like a quantum system's, but no known physical system has the zeros as its spectrum.""", None),

(4, "Riemann III: la prueba de 2026 y la frontera de verificación",
 "Riemann III: the 2026 proof and the verification frontier",
"""El 20 de noviembre de 2026, Levent Alpöge anunció una prueba de RH, y de su generalización a funciones L de Dirichlet, obtenida trabajando con Claude y publicada como unos 17 millones de líneas de Lean. Al día siguiente, dos kernels independientes la habían aceptado, y los enunciados coinciden con los de Mathlib. A la fecha de esta tesis no hay referato humano ni un artículo legible publicado. Estatus: V-MEDIA (verificada por máquina, no refereada).
La relevancia para la tesis no depende de que la prueba sobreviva. Depende del contraste. En 2025, un sistema del mismo linaje produjo en esta conversación matemática decorativa, sin ningún verificador externo. En 2026, un sistema de ese linaje produjo una prueba que un kernel acepta. Lo que separa ambos resultados no es el tono ni la seguridad del texto. Es la existencia de una frontera de verificación mecánica.
La regla que se adopta, y que esta tesis se aplica a sí misma, es que ningún enunciado matemático generado vale por su coherencia retórica, sino solo por su paso por un verificador. Por eso la TMP es CONJETURA y no teorema.""",
"""On 20 November 2026, Levent Alpöge announced a proof of RH, and of its generalization to Dirichlet L-functions, obtained working with Claude and released as about 17 million lines of Lean. By the next day two independent kernels had accepted it, and the statements match Mathlib's. As of this thesis there is no human refereeing and no readable paper. Status: V-MEDIA (machine-verified, not refereed).
The relevance to this thesis does not depend on the proof surviving. It depends on the contrast. In 2025, a system of the same lineage produced decorative mathematics in this conversation, with no external verifier. In 2026, a system of that lineage produced a proof a kernel accepts. What separates the two results is not tone or textual confidence. It is the existence of a mechanical verification frontier.
The rule adopted, and which this thesis applies to itself, is that no generated mathematical statement counts for its rhetorical coherence, only for passing through a verifier. That is why the PMT is a CONJECTURE and not a theorem.""", None),

# ---------------- MOVIMIENTO V ----------------
(5, "Qué cambia si RH queda refereada, y qué no cambia en cuántica",
 "What changes if RH is refereed, and what does not change in quantum",
"""Si la prueba de 2026 sobrevive al referato, cientos de resultados condicionales pasan a ser incondicionales: cotas del término de error en el teorema de los números primos (|π(x) − Li(x)| = O(√x log x)), la versión determinista del test de primalidad de Miller bajo GRH y cotas sobre el menor no residuo cuadrático.
Para la computación cuántica, el efecto directo es acotado. El algoritmo de Shor no depende de RH. Algunos análisis de complejidad de algoritmos cuánticos de teoría de números (como el cálculo del grupo de clases) usan GRH para acotar el tamaño de bases de generadores, y esas cotas pasarían a ser incondicionales. Lo que no cambia es la conjetura de Hilbert–Pólya: una prueba de RH no implica que exista el operador. El puente cuántico con ζ sigue siendo de Grado II.""",
"""If the 2026 proof survives refereeing, hundreds of conditional results become unconditional: error-term bounds in the prime number theorem (|π(x) − Li(x)| = O(√x log x)), the deterministic version of Miller's primality test under GRH, and bounds on the least quadratic non-residue.
For quantum computing the direct effect is bounded. Shor's algorithm does not depend on RH. Some complexity analyses of number-theoretic quantum algorithms (such as class-group computation) use GRH to bound the size of generator bases, and those bounds would become unconditional. What does not change is the Hilbert–Pólya conjecture: a proof of RH does not imply the operator exists. The quantum bridge to ζ stays Grade II.""", None),

(5, "Morfismo de Grado II con La Compresión Imposible",
 "Grade II morphism with The Limits of Compression",
"""*La Compresión Imposible* estudia P vs NP desde la asimetría entre buscar y verificar. Esta tesis encuentra la misma asimetría en dos niveles. Primero, en la física: la medición verifica (proyecta, certifica un resultado) a un costo que la búsqueda de amplitudes no puede evitar. BBBV fija en Ω(√N) el precio de convertir búsqueda en certeza. Segundo, en la epistemología del corpus: la prueba Lean de RH muestra un buscador (el modelo) cuyo producto vale solo al pasar por un verificador (el kernel).
Mapeo explícito: búsqueda NP ↦ exploración de amplitudes ↦ generación del modelo; certificado polinomial ↦ medición proyectiva ↦ chequeo del kernel. La relación preservada es la asimetría de costo entre generar y certificar. Punto de ruptura: en complejidad, el certificado es corto por definición, mientras que la prueba de RH tiene 17 millones de líneas. La verificación es mecánica, pero no es corta.""",
"""*The Limits of Compression* studies P vs NP through the asymmetry between searching and verifying. This thesis finds the same asymmetry at two levels. First, in physics: measurement verifies (projects, certifies an outcome) at a cost amplitude search cannot avoid. BBBV fixes at Ω(√N) the price of turning search into certainty. Second, in the corpus epistemology: the Lean proof of RH shows a searcher (the model) whose output counts only after passing a verifier (the kernel).
Explicit mapping: NP search ↦ amplitude exploration ↦ model generation; polynomial certificate ↦ projective measurement ↦ kernel check. The preserved relation is the cost asymmetry between generating and certifying. Breaking point: in complexity the certificate is short by definition, while the RH proof has 17 million lines. Verification is mechanical, but it is not short.""", None),

(5, "Morfismo con La Productividad Prestada",
 "Morphism with Borrowed Productivity",
"""*La Productividad Prestada* estudia la alucinación de los modelos generativos y el costo de delegar sin verificar. El Capítulo 1 de esta tesis es un caso clínico de ese fenómeno en matemática: teoremas inventados con notación correcta, aceptados como "revolucionarios" por el propio sistema que los generó. Mapeo: salida no verificada ↦ estado no medido (alta coherencia retórica, cero certeza); verificación ↦ medición; costo de la verificación ↦ pérdida de visibilidad. La relación preservada es que la certeza se compra con la pérdida de la superposición de lecturas posibles.
Punto de ruptura: un estado cuántico no medido contiene información real, mientras que un texto alucinado puede no contener ninguna. La analogía sobreestima el valor del texto no verificado. Por eso el morfismo es de Grado II sobre la estructura de costo, y no se extiende al contenido.""",
"""*Borrowed Productivity* studies hallucination in generative models and the cost of delegating without verification. Chapter 1 of this thesis is a clinical case of that phenomenon in mathematics: invented theorems with correct notation, accepted as "revolutionary" by the very system that generated them. Mapping: unverified output ↦ unmeasured state (high rhetorical coherence, zero certainty); verification ↦ measurement; verification cost ↦ visibility loss. The preserved relation is that certainty is bought with the loss of the superposition of possible readings.
Breaking point: an unmeasured quantum state carries real information, while a hallucinated text may carry none. The analogy overestimates the value of unverified text. That is why the morphism is Grade II on the cost structure, and does not extend to content.""", None),

(5, "Agenda derivada",
 "Derived agenda",
"""1. Estimar κ_∞ con n ∈ {128, 256, 512} y al menos 200 muestras por punto, con una grilla fina en [0,03, 0,12]. Método: el mismo código, que corre en un CPU de escritorio en horas.
2. Medir κ fuera de Clifford: brickwork de Haar en n ≤ 24 con vector de estado, para ver si κ es universal o depende del conjunto de compuertas.
3. Test de P2-FNBR: fidelidad de QFT bajo mediciones aleatorias en función de p y de n.
4. Test de P4-FNBR: orden de medición guiado por (D_i, V_i) contra orden aleatorio.
5. Mesetas estériles bajo monitoreo (Capítulo 27).
6. Formalizar en Lean 4 + Mathlib la identidad V = C_l1 y la cota de dualidad para el caso de qubits. Es el primer paso para que esta tesis pase su propia regla de frontera de verificación.
7. Seguir el referato de la prueba de RH y actualizar el Capítulo 31 a V-ALTA o retirarlo.""",
"""1. Estimate κ_∞ with n ∈ {128, 256, 512} and at least 200 samples per point, with a fine grid on [0.03, 0.12]. Method: the same code, which runs on a desktop CPU in hours.
2. Measure κ outside Clifford: Haar brickwork at n ≤ 24 with state vectors, to see whether κ is universal or gate-set dependent.
3. Test of P2-FNBR: QFT fidelity under random measurements as a function of p and n.
4. Test of P4-FNBR: (D_i, V_i)-guided measurement order versus random order.
5. Barren plateaus under monitoring (Chapter 27).
6. Formalize in Lean 4 + Mathlib the identity V = C_l1 and the duality bound for the qubit case. It is the first step for this thesis to pass its own verification-frontier rule.
7. Track the refereeing of the RH proof and update Chapter 31 to V-ALTA or retract it.""", None),

(5, "Conclusiones: el diseñador de colapso, redefinido",
 "Conclusions: the collapse designer, redefined",
"""La pregunta original era si se puede identificar qué es onda y qué es partícula "no como observador sino como creador con reglas". La respuesta es sí, con cuatro reglas que son teoremas o estimaciones y no metáforas.
(1) La onda se mide (V = C_l1, s = S/(n/2)) y la partícula también (D, p). Ambas están ligadas por D² + V² ≤ 1 en un qubit y por una transición en p_c en muchos qubits.
(2) El creador elige el instrumento, no el resultado (Kraus, medición diferida).
(3) El colapso dirigido cuesta Θ(1/a) (BBBV), y el gratuito equivale a PP (Aaronson).
(4) En circuitos que deben interferir y extraer a la vez, el producto s·p está acotado por κ, estimado aquí en κ(128) ≈ 0,025 para Clifford brickwork (κ(n) todavía baja con n), con óptimo cerca de p_c/2.
Lo que se descarta de 2025: creación de información, entropía negativa, P = NP por colapso y teoremas sin prueba. Lo que se conserva: la intuición de que la medición es una herramienta de diseño, ahora con su precio escrito.
Pregunta abierta: si κ resulta universal entre conjuntos de compuertas, ¿es una constante de la teoría de la información cuántica o un artefacto de la geometría de la cadena?""",
"""The original question was whether one can identify what is wave and what is particle "not as observer but as creator with rules". The answer is yes, with four rules that are theorems or estimates, not metaphors.
(1) The wave is measurable (V = C_l1, s = S/(n/2)) and so is the particle (D, p). They are tied by D² + V² ≤ 1 for one qubit and by a transition at p_c for many qubits.
(2) The creator chooses the instrument, not the outcome (Kraus, deferred measurement).
(3) Directed collapse costs Θ(1/a) (BBBV), and free collapse is equivalent to PP (Aaronson).
(4) In circuits that must interfere and extract at once, the product s·p is bounded by κ, estimated here at κ(128) ≈ 0.025 for Clifford brickwork (κ(n) still falling with n), with optimum near p_c/2.
Discarded from 2025: information creation, negative entropy, P = NP via collapse, and theorems without proof. Kept: the intuition that measurement is a design tool, now with its price written down.
Open question: if κ turns out universal across gate sets, is it a constant of quantum information theory or an artefact of chain geometry?""", None),

(5, "SENTINEL",
 "SENTINEL",
"""Debilidades sustantivas, sin cosmética:
1. κ(128) ≈ 0,025 se apoya en n ≤ 128, 200 muestras y una grilla de paso 0,01. κ(n) baja (0,034; 0,030; 0,027; 0,025) con escalones significativos pero cada vez menores: no hay límite estimado, y s(p; n) todavía deriva con n a p pequeño. Necesita n ≥ 256 y un análisis de tamaño finito. Estado: ESTIMACIÓN pendiente de V10.
2. La forma funcional s·p ≤ κ es una elección. Alternativas como s·p^α o s + λp no fueron descartadas formalmente. El argumento a favor del producto es cualitativo (anulación en los extremos).
3. Los resultados valen para Clifford brickwork con mediciones Z. La universalidad de κ no está probada.
4. P2, P3 y P4 no tienen todavía experimento ejecutado, salvo P3 en forma parcial.
5. El Capítulo 31 depende de una prueba sin referato (V-MEDIA). Si se retracta, el contraste de verificación se mantiene, pero el ejemplo cambia de signo.
6. El Capítulo 27 es CONJETURA ESPECULATIVA sin dato propio.
7. Las cotas de profundidad del Capítulo 25 se citan de memoria de la literatura y requieren V10 de los enunciados exactos.
8. Esta tesis no pasó por un verificador formal. Por su propia regla (Capítulo 31), sus proposiciones originales siguen siendo conjeturas hasta que eso ocurra.""",
"""Substantive weaknesses, no cosmetics:
1. κ(128) ≈ 0.025 rests on n ≤ 128, 200 samples and a 0.01 grid step. κ(n) falls (0.034; 0.030; 0.027; 0.025) with significant but shrinking steps: no limit is estimated, and s(p; n) still drifts with n at small p. It needs n ≥ 256 and a finite-size analysis. Status: ESTIMATE awaiting V10.
2. The functional form s·p ≤ κ is a choice. Alternatives such as s·p^α or s + λp were not formally ruled out. The case for the product is qualitative (vanishing at the extremes).
3. Results hold for Clifford brickwork with Z measurements. The universality of κ is not proven.
4. P2, P3 and P4 have no executed experiment yet, except P3 partially.
5. Chapter 31 depends on an unrefereed proof (V-MEDIA). If it is retracted, the verification contrast stands, but the example flips sign.
6. Chapter 27 is a SPECULATIVE CONJECTURE with no own data.
7. The depth bounds in Chapter 25 are quoted from memory of the literature and need V10 of the exact statements.
8. This thesis has not passed through a formal verifier. By its own rule (Chapter 31), its original propositions remain conjectures until that happens.""", None),
]

REFS = [
 "Aaronson, S. (2005). Quantum computing, postselection, and probabilistic polynomial-time. Proc. R. Soc. A 461, 3473.",
 "Aaronson, S. & Gottesman, D. (2004). Improved simulation of stabilizer circuits. Phys. Rev. A 70, 052328.",
 "Anthropic (2026, ago.). Learning more about Claude's mathematical capabilities. anthropic.com/research/riemann-zeta.",
 "Alpöge, L. (2026, nov. 20). Anuncio de prueba de RH/GRH con formalización Lean (sitio personal). [V-MEDIA, sin referato]",
 "Baumgratz, T., Cramer, M. & Plenio, M. B. (2014). Quantifying coherence. Phys. Rev. Lett. 113, 140401.",
 "Bender, C. M., Brody, D. C. & Müller, M. P. (2017). Hamiltonian for the zeros of the Riemann zeta function. Phys. Rev. Lett. 118, 130201.",
 "Bennett, C., Bernstein, E., Brassard, G. & Vazirani, U. (1997). Strengths and weaknesses of quantum computing. SIAM J. Comput. 26, 1510.",
 "Berry, M. V. & Keating, J. P. (1999). The Riemann zeros and eigenvalue asymptotics. SIAM Review 41, 236.",
 "Coles, P. J., Kaniewski, J. & Wehner, S. (2014). Equivalence of wave–particle duality to entropic uncertainty. Nat. Commun. 5, 5814.",
 "Conrey, J. B. (1989). More than two fifths of the zeros of the Riemann zeta function are on the critical line. J. reine angew. Math. 399, 1.",
 "Englert, B.-G. (1996). Fringe visibility and which-way information: an inequality. Phys. Rev. Lett. 77, 2154.",
 "Gidney, C. (2021). Stim: a fast stabilizer circuit simulator. Quantum 5, 497.",
 "Greenberger, D. M. & Yasin, A. (1988). Simultaneous wave and particle knowledge in a neutron interferometer. Phys. Lett. A 128, 391.",
 "Gullans, M. J. & Huse, D. A. (2020). Dynamical purification phase transition induced by quantum measurements. Phys. Rev. X 10, 041020.",
 "Hillery, M. (2016). Coherence as a resource in decision problems: the Deutsch-Jozsa algorithm and a variation. Phys. Rev. A 93, 012111.",
 "Holevo, A. S. (1973). Bounds for the quantity of information transmitted by a quantum communication channel. Probl. Inf. Transm. 9, 177.",
 "Ionicioiu, R. & Terno, D. R. (2011). Proposal for a quantum delayed-choice experiment. Phys. Rev. Lett. 107, 230406.",
 "Li, Y., Chen, X. & Fisher, M. P. A. (2018). Quantum Zeno effect and the many-body entanglement transition. Phys. Rev. B 98, 205136.",
 "Li, Y., Chen, X. & Fisher, M. P. A. (2019). Measurement-driven entanglement transition in hybrid quantum circuits. Phys. Rev. B 100, 134306.",
 "McClean, J. R. et al. (2018). Barren plateaus in quantum neural network training landscapes. Nat. Commun. 9, 4812.",
 "Misra, B. & Sudarshan, E. C. G. (1977). The Zeno's paradox in quantum theory. J. Math. Phys. 18, 756.",
 "Montgomery, H. L. (1973). The pair correlation of zeros of the zeta function. Proc. Symp. Pure Math. 24, 181.",
 "Nielsen, M. A. & Chuang, I. L. (2000). Quantum Computation and Quantum Information. Cambridge University Press.",
 "Piroli, L., Styliaris, G. & Cirac, J. I. (2021). Quantum circuits assisted by local operations and classical communication. Phys. Rev. Lett. 127, 220503.",
 "Pratt, K., Robles, N., Zaharescu, A. & Zeindler, D. (2020). More than five-twelfths of the zeros of ζ are on the critical line. Res. Math. Sci. 7, 2.",
 "Raussendorf, R. & Briegel, H. J. (2001). A one-way quantum computer. Phys. Rev. Lett. 86, 5188.",
 "Skinner, B., Ruhman, J. & Nahum, A. (2019). Measurement-induced phase transitions in the dynamics of entanglement. Phys. Rev. X 9, 031009.",
 "Stokes, J., Izaac, J., Killoran, N. & Carleo, G. (2020). Quantum natural gradient. Quantum 4, 269.",
 "Tantivasadakarn, N., Thorngren, R., Vishwanath, A. & Verresen, R. (2022). Long-range entanglement from measuring symmetry-protected topological phases. arXiv:2112.01519.",
 "Wootters, W. K. & Zurek, W. H. (1979). Complementarity in the double-slit experiment. Phys. Rev. D 19, 473.",
]
