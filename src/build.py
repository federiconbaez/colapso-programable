import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                PageBreak, Table, TableStyle, Image, KeepTogether)
from reportlab.platypus.tableofcontents import TableOfContents
import content as C

F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", F + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVI", F + "DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("DVM", F + "DejaVuSansMono.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("DV", normal="DV", bold="DVB", italic="DVI", boldItalic="DVB")

lang = sys.argv[1]
ES = lang == "es"
L = lambda es, en: es if ES else en

body = ParagraphStyle("b", fontName="DV", fontSize=10, leading=14.5, alignment=TA_JUSTIFY, spaceAfter=7)
h1 = ParagraphStyle("h1", fontName="DVB", fontSize=15, leading=19, spaceAfter=12, textColor=colors.HexColor("#0b1f3a"))
title = ParagraphStyle("t", fontName="DVB", fontSize=24, leading=30, alignment=TA_CENTER, textColor=colors.HexColor("#0b1f3a"))
sub = ParagraphStyle("s", fontName="DVI", fontSize=12, leading=16, alignment=TA_CENTER)
cen = ParagraphStyle("c", fontName="DV", fontSize=10.5, leading=15, alignment=TA_CENTER)
boxs = ParagraphStyle("bx", fontName="DV", fontSize=9.3, leading=13.2, alignment=TA_JUSTIFY)
mono = ParagraphStyle("m", fontName="DVM", fontSize=8.8, leading=12.5)
ref = ParagraphStyle("r", fontName="DV", fontSize=8.6, leading=11.5, leftIndent=12, firstLineIndent=-12, spaceAfter=3)

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def box(text, bg, border, style=boxs, tc=colors.black):
    st = ParagraphStyle("x", parent=style, textColor=tc)
    t = Table([[Paragraph(esc(text), st)]], colWidths=[16 * cm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg), ("BOX", (0, 0), (-1, -1), 1.2, border),
                           ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                           ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    return t

RED = (colors.HexColor("#fdecec"), colors.HexColor("#b3261e"))
PUR = (colors.HexColor("#f2ecfb"), colors.HexColor("#5b2a9e"))
GRN = (colors.HexColor("#e9f6ec"), colors.HexColor("#1e7b3a"))
BLU = (colors.HexColor("#e8f0fb"), colors.HexColor("#1f4e9e"))

class Doc(BaseDocTemplate):
    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name == "h1":
            self.notify("TOCEntry", (0, f.getPlainText(), self.page))

def footer(c, d):
    c.saveState(); c.setFont("DV", 7.5); c.setFillColor(colors.grey)
    c.drawString(2.5 * cm, 1.3 * cm, "© 2026 Federico Nicolas Baez Rizzo — " + (C.META["t_es"] if ES else C.META["t_en"]))
    c.drawRightString(18.5 * cm, 1.3 * cm, str(d.page)); c.restoreState()

out = f"La_Dimension_Programable_del_Colapso_{lang.upper()}.pdf" if ES else "The_Programmable_Dimension_of_Collapse_EN.pdf"
doc = Doc(out, pagesize=A4, leftMargin=2.5 * cm, rightMargin=2.5 * cm, topMargin=2.3 * cm, bottomMargin=2.2 * cm,
          title=C.META["t_es"] if ES else C.META["t_en"], author="Federico Nicolas Baez Rizzo")
doc.addPageTemplates([PageTemplate(frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height)], onPage=footer)])

S = []
S += [Spacer(1, 5 * cm), Paragraph(C.META["t_es"] if ES else C.META["t_en"], title), Spacer(1, 0.6 * cm),
      Paragraph(C.META["s_es"] if ES else C.META["s_en"], sub), Spacer(1, 2.2 * cm),
      Paragraph("Federico Nicolas Baez Rizzo", cen), Paragraph(L("Corpus CORTEX-9 · Buenos Aires · diciembre de 2026", "CORTEX-9 corpus · Buenos Aires · December 2026"), cen),
      Spacer(1, 3 * cm),
      Paragraph(esc(L("© 2026 Federico Nicolas Baez Rizzo. Este documento y las proposiciones identificadas con sufijo FNBR constituyen contribución intelectual original, protegida desde su creación por la Ley 11.723 (Argentina) y el Convenio de Berna. La reproducción, adaptación o uso comercial sin atribución expresa requiere autorización del autor.",
                     "© 2026 Federico Nicolas Baez Rizzo. This document and the propositions marked with the FNBR suffix are original intellectual contributions, protected from creation by Law 11.723 (Argentina) and the Berne Convention. Reproduction, adaptation or commercial use without express attribution requires the author's permission.")), ParagraphStyle("n", parent=cen, fontSize=8)),
      PageBreak()]
disc = L("AVISO. Esta tesis es trabajo independiente, sin afiliación institucional ni referato. Las cifras llevan etiqueta FNBR-VERITAS (V-ALTA / V-MEDIA / ESTIMACIÓN / CONJETURA / ILUSTRATIVO). Los resultados de simulación son propios, reproducibles (semilla 20261203) y de escala limitada. La prueba de la hipótesis de Riemann de noviembre de 2026 se trata como V-MEDIA: verificada por máquina, no refereada.",
         "NOTICE. This thesis is independent work, with no institutional affiliation or peer review. Figures carry FNBR-VERITAS labels (V-ALTA / V-MEDIA / ESTIMATE / CONJECTURE / ILLUSTRATIVE). Simulation results are the author's own, reproducible (seed 20261203) and of limited scale. The November 2026 proof of the Riemann hypothesis is treated as V-MEDIA: machine-verified, not refereed.")
S += [box(disc, *RED), Spacer(1, 0.8 * cm)]
abs_en = ("Abstract. Asked whether wave and particle behaviour can be identified \"not as observer but as creator\", a 2025 language-model conversation produced impossible claims: information creation, negative entropy and P = NP via controlled collapse. This thesis audits that failure and rebuilds the question with a real formalism. Wave behaviour is measurable as coherence (V = C_l1) and, in many-body circuits, as half-chain entanglement density s; particle behaviour as distinguishability D and measurement rate p. Theorems fix the designer's limits: the designer chooses the instrument, not the outcome; deferred measurement leaves BQP unchanged; free postselection equals PP; directed collapse costs Θ(1/a) by BBBV; Holevo forbids extracting more than n bits. What measurement does buy is resource advantage at fixed size, which becomes abrupt at the measurement-induced transition p_c. We propose the Programmable Measurement Trilemma, s·p ≤ κ(n), and estimate κ(128) ≈ 0.025 (κ(n) still falling with n) with optimum p* ≈ p_c/2 from our own stabilizer simulations (Clifford brickwork, n ≤ 128), plus a local (D_i, V_i) meter for ordering mid-circuit measurements. Riemann enters twice: the Fubini–Study/Fisher–Rao geometry of state space, and the 2026 machine-verified (unrefereed) proof of RH obtained with Claude, read as evidence that generated mathematics counts only past a verification frontier. Every original proposition carries its refutation test.")
S += [Paragraph(esc(abs_en), ParagraphStyle("a", parent=body, fontName="DVI", fontSize=9.3, leading=13)), PageBreak()]

import dedic
def fit_page(head, text):
    W, H = doc.width, doc.height * 1.04
    best = None
    lo, hi = 8.0, 20.0
    for _ in range(30):
        fs = (lo + hi) / 2
        hs = ParagraphStyle("dh", parent=cen, fontName="DVB", fontSize=fs * 1.25, leading=fs * 1.6, spaceAfter=fs)
        ps = ParagraphStyle("dp", parent=body, fontName="DVI", fontSize=fs, leading=fs * 1.55, spaceAfter=fs * 0.6)
        fl = ([Paragraph(esc(head), hs)] if head else []) + [Paragraph(esc(p.strip()), ps) for p in text.split("\n") if p.strip()]
        h = sum(f.wrap(W, H)[1] + f.getSpaceAfter() for f in fl)
        if h <= H: lo, best = fs, fl
        else: hi = fs
    from reportlab.platypus import KeepInFrame
    return [KeepInFrame(doc.width, doc.height - 12, best, mode='shrink')]
for who, pages in (dedic.DED_ES if ES else dedic.DED_EN):
    S += fit_page(L("Dedicatoria — ", "Dedication — ") + who, pages[0]) + [PageBreak()]
    S += fit_page(None, pages[1]) + [PageBreak()]

toc = TableOfContents(); toc.levelStyles = [ParagraphStyle("toc", fontName="DV", fontSize=9.2, leading=12.5)]
S += [Paragraph(L("Índice", "Contents"), ParagraphStyle("ih", parent=h1)), toc, PageBreak()]

pre = L("Prefacio. Esta tesis se escribió desde Buenos Aires sin financiamiento institucional. Su costo material fue una suscripción a modelos y un CPU de escritorio, suficiente para la parte empírica gracias a la simulación de estabilizadores (Capítulo 18). La motivación es concreta: una conversación de 2025 en la que un modelo respondió con física inventada a una pregunta legítima. La tesis devuelve la pregunta a su forma correcta y le pone precio. No adelanto resultados aquí: cada uno está etiquetado en su capítulo y sus debilidades están en la SENTINEL.",
        "Preface. This thesis was written in Buenos Aires without institutional funding. Its material cost was a model subscription and a desktop CPU, enough for the empirical part thanks to stabilizer simulation (Chapter 18). The motivation is concrete: a 2025 conversation in which a model answered a legitimate question with invented physics. The thesis returns the question to its correct form and puts a price on it. No results are anticipated here: each is labelled in its chapter and its weaknesses are in the SENTINEL.")
S += [Paragraph(L("Prefacio", "Preface"), h1), Paragraph(esc(pre), body), PageBreak()]

cur = 0
for i, (mov, tes, ten, bes, ben, bx) in enumerate(C.CH, 1):
    if mov != cur:
        cur = mov
        dv = Table([[Paragraph(C.MOVS[mov][0 if ES else 1], ParagraphStyle("mv", fontName="DVB", fontSize=17, leading=22, textColor=colors.white, alignment=TA_CENTER))]],
                   colWidths=[16 * cm], rowHeights=[4 * cm])
        dv.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#0b1f3a")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
        S += [Spacer(1, 7 * cm), dv, PageBreak()]
    S.append(Paragraph(f"{L('Capítulo','Chapter')} {i}. {tes if ES else ten}", h1))
    for para in (bes if ES else ben).split("\n"):
        if para.strip(): S.append(Paragraph(esc(para.strip()), body))
    if bx == "FIG":
        S += [Image("../figures/fig_mipt.png", width=16 * cm, height=5.76 * cm),
              Paragraph(esc(L("Figura 1. Izquierda: densidad de entrelazamiento s(p) para n = 16, 32, 64, 128 (banda gris: región de transición). Derecha: p·s(p), cuyo máximo estima κ(n). Qué ver: a la izquierda de la banda s baja despacio y casi de forma constante con n (cociente s(2n)/s(n) ≈ 0,9–0,96); a la derecha la caída con n se acelera.",
                              "Figure 1. Left: entanglement density s(p) for n = 16, 32, 64, 128 (grey band: transition region). Right: p·s(p), whose maximum estimates κ(n). What to see: left of the band s falls slowly and almost steadily with n (ratio s(2n)/s(n) ≈ 0.9–0.96); right of it the decrease with n accelerates.")), ParagraphStyle("cap", parent=body, fontSize=8.5, leading=11.5, fontName="DVI"))]
    elif bx:
        kind, xes, xen = bx
        S += [Spacer(1, 4), box(xes if ES else xen, *(PUR if kind == "teo" else GRN), style=mono if kind == "teo" else boxs)]
    capa = L(f"CAPA · indexadores: Capítulo {i} de 37, «{tes}». Movimiento {mov}. Clave: dualidad onda-partícula, medición intermedia, FNBR.",
             f"CAPA · indexers: Chapter {i} of 37, “{ten}”. Movement {mov}. Keys: wave-particle duality, mid-circuit measurement, FNBR.")
    S += [Spacer(1, 6), box(capa, *BLU, style=ParagraphStyle("cp", parent=boxs, fontSize=8)), PageBreak()]

S += [Paragraph(L("Referencias", "References"), h1)] + [Paragraph(esc(r), ref) for r in C.REFS]
S += [Spacer(1, 0.4 * cm), Paragraph(esc(L("Código reproducible: mipt.py (Stim 1.16, semilla 20261203), entregado junto a este PDF.", "Reproducible code: mipt.py (Stim 1.16, seed 20261203), delivered with this PDF.")), body)]
S += [Spacer(1, 0.6 * cm), box(disc, *RED)]
doc.multiBuild(S)
print(out)
