#!/usr/bin/env python3
"""Overview figure of the Cerberus in Silico pipeline (landscape).

Run:  python pipeline.py      (needs matplotlib; writes pipeline.pdf / .svg / .png beside this file)

Every box and arrow follows scripts/certify.sh. Colours are light tints of the
logo (steel grey, iridescent lavender, gold accent). Coordinates are in points
on a 720 x 344 canvas, y pointing down.
"""
from pathlib import Path
import os, tempfile

OUT = Path(__file__).resolve().parent
os.environ.setdefault("MPLCONFIGDIR", tempfile.mkdtemp())

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Ellipse, Rectangle

# ---- palette: light tints of the logo
TEXT, SUB = "#2F333D", "#6A6F7B"          # slate
LINE = "#6B7280"                           # arrows
PANEL_F, PANEL_E = "#FAFAFC", "#D9DCE3"    # phase panels
SCR_F, SCR_E = "#F0F2F6", "#9199A8"        # script, no tokens (steel)
MOD_F, MOD_E = "#ECE9F8", "#8F87C4"        # model session (lavender)
LIB_F, LIB_E = "#FBF4DF", "#C6A75A"        # reference library (gold)
OUT_F, OUT_E = "#FFFDF6", "#C6A75A"        # deliverables
GOLD = "#B58A2E"                           # loop
WHITE = "#FFFFFF"
LW, DASH = 0.8, (0, (3, 2))
W, H = 720, 344

for f in sorted(Path("/Applications/Microsoft Word.app/Contents/Resources/DFonts").glob("Aptos*.ttf")):
    try: font_manager.fontManager.addfont(str(f))
    except (OSError, RuntimeError): pass
names = {f.name for f in font_manager.fontManager.ttflist}
FAMILY = next(n for n in ("Aptos", "Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans") if n in names)
matplotlib.rcParams.update({"font.family": FAMILY, "text.color": TEXT, "pdf.fonttype": 42,
                            "svg.fonttype": "none", "svg.hashsalt": "cerberus", "savefig.facecolor": WHITE})

fig = plt.figure(figsize=(W / 72, H / 72), facecolor=WHITE)
ax = fig.add_axes((0, 0, 1, 1)); ax.set(xlim=(0, W), ylim=(H, 0)); ax.set_axis_off()


def text(x, y, s, size=7, weight="normal", color=TEXT, ha="center", rot=0, style="normal"):
    ax.text(x, y, s, fontsize=size, fontweight=weight, color=color, ha=ha, va="center",
            rotation=rot, fontstyle=style, zorder=6)


def box(x, y, w, h, fill, edge, dashed=False, r=4, z=2, lw=LW):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", facecolor=fill,
                                edgecolor=edge, linewidth=lw, linestyle=DASH if dashed else "-", zorder=z))


def node(x, y, w, h, title, lines, kind="script", dashed=False):
    fill, edge = {"script": (SCR_F, SCR_E), "model": (MOD_F, MOD_E), "out": (OUT_F, OUT_E)}[kind]
    box(x, y, w, h, fill, edge, dashed)
    n = len(lines); top = y + h / 2 - (n * 9.2) / 2
    text(x + w / 2, top, title, 7.8, "bold")
    for i, s in enumerate(lines):
        text(x + w / 2, top + 10 + i * 9.2, s, 6.9, color=SUB if kind != "out" else TEXT)


def path(points, color=LINE, dashed=False, head=True, lw=LW):
    if len(points) > 2 or not head:
        pts = points if not head else points[:-1]
        ax.plot(*zip(*pts), color=color, linewidth=lw, linestyle=DASH if dashed else "-",
                solid_capstyle="butt", solid_joinstyle="round", zorder=3)
    if head:
        ax.add_patch(FancyArrowPatch(points[-2], points[-1], arrowstyle="-|>", mutation_scale=6.5, linewidth=lw,
                                     color=color, linestyle=DASH if dashed else "-", shrinkA=0, shrinkB=0, zorder=4))


def panel(x, w, num, title, tag):
    box(x, 10, w, 254, PANEL_F, PANEL_E, r=6, z=0, lw=0.7)
    text(x + 8, 23, f"{num}  {title}", 8.6, "bold", ha="left")
    text(x + w - 8, 23, tag, 6.6, color=SUB, ha="right", style="italic")


def cylinder(x, y, w, h, e=7):
    ax.add_patch(Rectangle((x, y + e / 2), w, h - e, facecolor=LIB_F, edgecolor="none", zorder=2))
    ax.plot([x, x], [y + e / 2, y + h - e / 2], color=LIB_E, lw=LW, zorder=3)
    ax.plot([x + w, x + w], [y + e / 2, y + h - e / 2], color=LIB_E, lw=LW, zorder=3)
    ax.add_patch(Ellipse((x + w / 2, y + h - e / 2), w, e, facecolor=LIB_F, edgecolor=LIB_E, linewidth=LW, zorder=2))
    ax.add_patch(Rectangle((x + 0.4, y + h - e - 2), w - 0.8, e / 2 + 2, facecolor=LIB_F, edgecolor="none", zorder=2))
    ax.add_patch(Ellipse((x + w / 2, y + e / 2), w, e, facecolor=LIB_F, edgecolor=LIB_E, linewidth=LW, zorder=3))


# ================= 1  Prepare (certify.sh stages 0, 0b, 1) =================
panel(6, 114, 1, "Prepare", "script")
node(14, 40, 98, 34, "Intake", ["code · data · spec"])
node(14, 88, 98, 38, "Baseline + data profile", ["original run twice"])
node(14, 140, 98, 38, "Match method cards", ["signatures in the code"])
path([(63, 74), (63, 88)]); path([(63, 126), (63, 140)])
cylinder(14, 204, 98, 50)
text(63, 226, "Reference library", 7.8, "bold"); text(63, 237, "principle cards · books", 6.9, color=SUB)
path([(63, 204), (63, 178)], color=LIB_E); text(67, 191, "cards", 6.6, color=SUB, ha="left")

# ================= 2  Audit (stages 2, 2b, 2c, 2m) =================
panel(142, 248, 2, "Audit", "3 model sessions + script")
# packets: X gets the list of matched cards, C the full cards (cert.py packet)
path([(112, 159), (136, 159), (136, 66), (150, 66)])
path([(136, 138), (150, 138)])
text(128, 100, "code · baseline · profile · brief", 6.5, color=SUB, rot=90)
node(150, 40, 100, 52, "Auditor X", ["reads forward,", "along the data flow"], "model")
node(150, 112, 100, 52, "Auditor C", ["reads back from each", "number · holds the cards"], "model")
text(200, 102, "private folders · no contact", 6.5, color=SUB, style="italic")
# findings + check scripts -> threshold (cert.py triage)
path([(250, 66), (262, 66), (262, 86), (274, 86)]); path([(250, 138), (262, 138), (262, 106), (274, 106)])
text(329, 52, "findings + check scripts", 6.6, color=SUB)
node(274, 70, 108, 52, "Materiality threshold", ["no evidence or no", "output effect → note"])
path([(329, 122), (329, 146)])
# S joins at grouping: its findings are not passed through the threshold script (cert.py merged)
node(274, 146, 108, 52, "Check + group", ["each check must show its", "defect on the original"])
node(150, 198, 100, 58, "Seat S", ["if a method has no card:", "reads ≤3 book sections,", "writes the card"], "model", dashed=True)
path([(200, 164), (200, 198)], dashed=True); text(204, 181, "method without card", 6.5, color=SUB, ha="left")
path([(112, 240), (150, 240)], color=LIB_E, dashed=True); text(131, 246, "books", 6.5, color=SUB)
path([(150, 218), (112, 218)], color=LIB_E, dashed=True); text(131, 212, "card", 6.5, color=SUB)
path([(250, 210), (329, 210), (329, 198)], dashed=True); text(290, 204, "findings_S", 6.5, color=SUB)
# method fit (stage 2m, both modes): alongside the audit, advisory; its one-page document is written at the finish
node(262, 220, 92, 36, "Method fit (M)", ["data · paper · cards", "→ METHOD_FIT.docx"], "model")

# ================= 3  Fix and verify (stages 3, 3b, 4) =================
panel(406, 212, 3, "Fix and verify", "model sessions + script")
path([(382, 172), (398, 172), (398, 63), (416, 63)]); text(393, 118, "FINDINGS_MERGED", 6.5, color=SUB, rot=90)
node(416, 40, 170, 46, "Fixer", ["fixes or rebuts each finding · smallest change", "ledger pre-checked by script"], "model")
path([(501, 86), (501, 108)]); text(506, 97, "work/ · LEDGER", 6.5, color=SUB, ha="left")
node(416, 108, 170, 52, "Run + compare + recheck", ["run corrected code · compare outputs",
                                                     "rerun reviewers' checks · blank fixer's notes"])
path([(501, 160), (501, 176)], head=False); path([(456, 176), (546, 176)], head=False)
path([(456, 176), (456, 190)], dashed=True); path([(546, 176), (546, 190)])
text(496, 168, "blind code", 6.5, color=SUB, ha="right"); text(506, 168, "OUTPUT_DIFF · CHECKS", 6.5, color=SUB, ha="left")
# the solid certifier (both modes) sits on the right so that the loop and the PASS arrow leave from it
node(416, 190, 80, 36, "Certifier 2", ["full mode only"], "model", dashed=True)
node(506, 190, 80, 36, "Certifier 1", ["new session"], "model")
text(501, 238, "certifiers read the code first, then the ledger", 6.6, color=SUB, style="italic")
text(501, 249, "stop: a round changes nothing and rebuts nothing new", 6.6, color=SUB, style="italic")
# loop: only a material defect starts another round
path([(586, 200), (598, 200), (598, 63), (586, 63)], color=GOLD, lw=1.0)
text(607, 131, "material defect only · ≤3 rounds (lite ≤2)", 6.6, color=GOLD, rot=90)

# ================= 4  Finish (cert.py finish) =================
panel(626, 88, 4, "Finish", "script")
path([(586, 217), (626, 217)]); text(606, 223, "all PASS", 6.5, color=SUB)
node(634, 40, 72, 44, "certified/", ["corrected code", "CHANGES.diff"], "out")
node(634, 96, 72, 62, "CERTIFICATE", ["verdicts · not verified", "below threshold", "author decisions"], "out")
node(634, 168, 72, 24, "REPORT.docx", [], "out")
box(634, 200, 72, 24, OUT_F, OUT_E); text(670, 212, "METHOD_FIT.docx", 7.0, "bold")
text(670, 234, "else NOT CERTIFIED:", 6.5, color=SUB, style="italic")
text(670, 244, "open items go", 6.5, color=SUB, style="italic"); text(670, 254, "to the author", 6.5, color=SUB, style="italic")
# early exit: no finding and every auditor PASS -> the original is certified unchanged
path([(366, 198), (366, 272), (670, 272), (670, 264)])
text(518, 278.5, "no finding, all PASS → original certified unchanged", 6.6, color=SUB)

# ================= threshold inset and legend =================
box(6, 288, 468, 50, WHITE, PANEL_E, r=5, z=0, lw=0.7)
text(14, 298, "Materiality threshold (any one criterion)", 7.6, "bold", ha="left")
rows = [("Blocking", "sign · conclusion · estimate or SE moves ≥10% or ≥1 SE · number is not what its label says · does not run / not reproducible", GOLD),
        ("Should-fix", "changes an output but meets no criterion → fixed once, never starts another round", TEXT),
        ("Not a finding", "changes no output (style, naming, layout, an equally valid function, speed)", SUB)]
for i, (k, v, c) in enumerate(rows):
    text(14, 309 + i * 9.6, k, 6.7, "bold", color=c, ha="left"); text(62, 309 + i * 9.6, v, 6.7, color=TEXT, ha="left")

lx, ly = 486, 297
box(lx, ly - 5, 16, 10, SCR_F, SCR_E, r=2); text(lx + 21, ly, "script, no tokens", 6.8, ha="left")
box(lx + 112, ly - 5, 16, 10, MOD_F, MOD_E, r=2); text(lx + 133, ly, "model session", 6.8, ha="left")
box(lx, ly + 11, 16, 10, WHITE, LINE, dashed=True, r=2); text(lx + 21, ly + 16, "full mode only", 6.8, ha="left")
box(lx + 112, ly + 11, 16, 10, LIB_F, LIB_E, r=2); text(lx + 133, ly + 16, "library · deliverables", 6.8, ha="left")
path([(lx, ly + 32), (lx + 16, ly + 32)]); text(lx + 21, ly + 32, "artefact handed on", 6.8, ha="left")
path([(lx + 112, ly + 32), (lx + 128, ly + 32)], color=GOLD, lw=1.0); text(lx + 133, ly + 32, "another round", 6.8, ha="left")

for ext, kw in (("pdf", {}), ("svg", {}), ("png", {"dpi": 300})):
    fig.savefig(OUT / f"pipeline.{ext}", **kw)
print(f"Wrote pipeline.pdf/.svg/.png in {OUT} · font {FAMILY} · {W / 72 * 2.54:.1f} x {H / 72 * 2.54:.1f} cm")
