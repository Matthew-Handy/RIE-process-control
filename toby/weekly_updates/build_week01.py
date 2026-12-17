# Weekly update deck in the Rose-Hulman template (same template/format as the ENTEK design review).
# Re-use: copy, set WEEK/DATE, edit slide content. Figures come from week01_figs/make_figs.py.
import os, copy
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = r"C:\Users\lingtg\Downloads\OE 416 - Template - Individual Design Review.pptx"
OUT = os.path.join(HERE, "Week01_2026-12-02.pptx")
FIG = os.path.join(HERE, "week01_figs")
RED = RGBColor(0xB5, 0x09, 0x38); K = RGBColor(0x17, 0x17, 0x17); G = RGBColor(0x66, 0x66, 0x66)
BLUE = RGBColor(0x31, 0x55, 0x78); LG = RGBColor(0xD8, 0xD8, 0xD8); WHITE = RGBColor(255, 255, 255); PALE = RGBColor(0xF1, 0xF1, 0xF1)

prs = Presentation(TEMPLATE)
for sldId in list(prs.slides._sldIdLst)[1:]:            # keep the template cover only
    prs.part.drop_rel(sldId.rId); prs.slides._sldIdLst.remove(sldId)
cover = prs.slides[0]
LAYOUT = prs.slide_layouts[3]                            # "Title only": title + red rule + logo from master
n = {"i": 1}

def text(slide, x, y, w, h, s, size=18, bold=False, color=K, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    b = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = b.text_frame; tf.word_wrap = True
    tf.vertical_anchor = anchor; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = align; r = p.add_run(); r.text = s
    r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = "Arial"; return b

def bullets(slide, x, y, w, h, items, size=17, gap=8):
    b = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = b.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.space_after = Pt(gap)
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", "228600"); pPr.set("indent", "-228600")
        bu = pPr.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}buChar", {"char": "\u2022"}); pPr.append(bu)
        r = p.add_run(); r.text = it; r.font.size = Pt(size); r.font.color.rgb = K; r.font.name = "Arial"
    return b

def pic(slide, name, x, y, w=None, h=None):
    path = os.path.join(FIG, name); iw, ih = Image.open(path).size
    if w and not h: h = w * ih / iw
    if h and not w: w = h * iw / ih
    slide.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h)); return w, h

def new(title, notes):
    s = prs.slides.add_slide(LAYOUT); n["i"] += 1
    s.shapes.title.text = title
    s.notes_slide.notes_text_frame.text = notes
    return s

def takeaway(s, t, src):
    text(s, 0.55, 6.05, 8.9, 0.6, t, size=21, bold=True, color=RED)
    text(s, 0.55, 6.72, 6.0, 0.3, src, size=11, color=G)

def table(s, x, y, w, rows, widths, size=14, rh=0.4):
    gs = s.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(rh * len(rows))); t = gs.table
    tblPr = gs._element.graphic.graphicData.tbl.tblPr
    for a in ("bandRow", "firstRow"): tblPr.set(a, "0")
    sid = tblPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}tableStyleId")
    if sid is not None: sid.text = "{5940675A-B579-460E-94D1-54222C63F5DA}"   # "No Style, Table Grid"
    for j, cw in enumerate(widths): t.columns[j].width = Inches(cw)
    for i, row in enumerate(rows):
        t.rows[i].height = Inches(rh)
        for j, v in enumerate(row):
            c = t.cell(i, j); c.fill.solid(); c.fill.fore_color.rgb = PALE if i == 0 else WHITE
            c.margin_left = c.margin_right = Inches(0.08); c.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = c.text_frame.paragraphs[0]; r = p.add_run(); r.text = v; r.font.name = "Arial"; r.font.size = Pt(size)
            r.font.bold = i == 0; r.font.color.rgb = RED if i == 0 else K
    return t

def box(s, x, y, w, h, t, fill=WHITE, line=K, color=K, size=15, bold=False, lw=1.5):
    b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    b.fill.solid(); b.fill.fore_color.rgb = fill; b.line.color.rgb = line; b.line.width = Pt(lw); b.shadow.inherit = False
    tf = b.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.05)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = t
    r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = "Arial"; return b

def arrow(s, x, y, w):
    a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x), Inches(y), Inches(w), Inches(0.22))
    a.fill.solid(); a.fill.fore_color.rgb = BLUE; a.line.fill.background(); a.shadow.inherit = False

# ---------------- cover ----------------
cover.shapes.title.text = "OES endpoint detection, FLRIE300-C RIE"
for sh in cover.placeholders:
    if sh.placeholder_format.idx == 1:
        sh.top = Inches(4.1); sh.left = sh.left; sh.width = sh.width; sh.height = Inches(1.5)
        sh.text_frame.text = "Weekly update 1, December 4, 2026\nToby Ling, NE490 directed study\nLab session December 2, 2026"
text(cover, 1.0, 5.95, 8.4, 0.3, "Research skills I am developing this quarter (NE490 syllabus)", size=14, bold=True, color=RED)
bullets(cover, 1.0, 6.3, 4.1, 1.0, ["Find and interpret primary literature", "Formulate a hypothesis from the literature", "Design an experiment to test it"], size=12, gap=2)
bullets(cover, 5.2, 6.3, 4.3, 1.0, ["Identify root causes of failed experiments", "Find next steps from null results", "Interpret data against hypothesis and literature"], size=12, gap=2)
cover.notes_slide.notes_text_frame.text = ("Weekly update 1. Covers lab session 2026-12-02 (first run) and literature review done 2026-12-02 to 12-04. "
    "Template: Rose-Hulman design review template (same as the ENTEK design review). Repo: NE490 RIE/2026_Winter_Directed_Study. "
    "These slides are also the independent-study documentation for the week: each slide's notes list its data source and caveats. "
    "Research skills on this slide are chosen from the syllabus list (Research Skills section, NE290/NE490 Directed Study, Dr. Marincel): literature, hypothesis, experiment design, root causes, null results, interpretation. "
    "Skills not listed here (conduct experiment, analyze data, bigger picture) are still practised but not the focus.")

# ---------------- 2 result ----------------
s = new("Result: one candidate endpoint event",
 "WHAT: Two OES ratios from the Session 1 baseline run (25 sccm CF4, 5 sccm Ar, 100 W ICP, 20 W bias, 100 mm SiO2 wafer, 13:50 etch step). "
 "Ratios are 5 s trailing means, normalised to the 158-188 s mean.\nNUMBERS: event 188-226 s after ICP on = 11:35:09-11:35:47 (tool PC clock). 703.4/706.9 falls 23 %; 387.2/336.9 rises 54 %. Midpoint about 207 s; "
 "an independent interference-fringe extrapolation gives about 196 s.\nCAVEATS: one run; no thickness measured at the event; post-etch Filmetrics read 0.0 nm at 3 spots (limit about 10-15 nm; no fresh baseline), so no rate was measured; "
 "if the oxide cleared the rate is at least 148.6 nm / 13.83 min = 10.7 nm/min (candidate 23-47 nm/min if the event is the clear). Other explanations (coupling or matching-network state, residual nitrogen pumping out, chamber walls) are not excluded.\n"
 "SOURCES: analysis/2026-12-02_session1/tables/A_oes_trend_0p5s.csv; figure script weekly_updates/week01_figs/make_figs.py; audit analysis/.../C_AUDIT_AND_NEXT_STEPS.md [15].")
pic(s, "F1_event.png", 0.45, 1.1, w=9.1)
takeaway(s, "Candidate oxide clear at 3.1-3.8 min. One run, not validated", "Source: Session 1 OES trend, 0.5 s [15]")

# ---------------- 3 conditions ----------------
s = new("Run conditions and deviations",
 "WHAT: Pressure and gas flows from DATALOG_2026-12-02 (1 s), aligned to ICP on (11:32:01.7). Grey = bias-only phase: recipe step 7 turns bias on, step 8 waits for 0.01 Torr while GV1 is closed by hand, ICP is step 14.\n"
 "NUMBERS: bias on 11:29:15.7, ICP on 11:32:01.7 (166 s bias-only), RF off 11:45:50.9. CF4 25.2 -> 30.4 sccm (+20 %) and Ar 5.6 -> 6.6 sccm (+19 %) as the PID raised both flows; mean pressure 8.3 mTorr against the 10 mTorr setpoint (gauge trusted to about 1 mTorr).\n"
 "DEVIATIONS: wafer case labelled 110 nm measured 148.6 nm (145-152, five spots) so step 15 was reset from 10:00 to 13:50; recipe edited and saved with Save As; OES channel wavelengths set by the operator (names kept); Filmetrics after the etch had no new baseline (over 2 h old); "
 "WATER FLOW, WATER TEMP, GAS FLOW, DOOR, OES COMM alarms were found shelved (unknown who); phone clock 3 min behind the tool PC, so all times use the PC clock; DC bias is not logged.\n"
 "SOURCES: tables/aligned_1s.csv, tables/events.csv, lab_sessions/2026-12-02.md [15].")
pic(s, "F2_conditions.png", 0.35, 1.1, w=5.9)
text(s, 6.4, 1.15, 3.2, 0.3, "Anomalies", size=17, bold=True, color=RED)
bullets(s, 6.4, 1.5, 3.2, 2.4, ["Wafer: label 110 nm, measured 148.6 nm", "Bias on 166 s before ICP", "PID raised flows 20 %", "Filmetrics 0.0 nm, no fresh baseline", "Alarms found shelved"], size=14, gap=5)
text(s, 6.4, 3.95, 3.2, 0.3, "Beyond the SOP", size=17, bold=True, color=RED)
bullets(s, 6.4, 4.3, 3.2, 1.6, ["Recipe step 15 edited (Save As)", "OES wavelengths set on 10 of 12 channels"], size=14, gap=5)
takeaway(s, "The 166 s bias-only phase is the largest unknown in the rate", "Source: DATALOG 2026-12-02 (1 s) [15]")

# ---------------- 4 channels ----------------
s = new("What each OES channel sees",
 "WHAT: Channel wavelengths as stored on the spectrometer, coloured by most likely identity. Names in PLASMICON/OES Capture are stale and unchanged (e.g. 'OH-related' at 336.9, 'CH-related' at 387.2, 'SiF candidate' at 439.4); a name-to-wavelength map is kept per session.\n"
 "BASIS: NIST ASD line lists [1]; N2 band tables [2]; CO bands [3]; CN violet [4], [13]; SiF 436.8/440 nm [5], [6]; F 703.7 / Ar 750.4 actinometry [8]. Line width (about 2.4 nm FWHM) and pixel spacing (0.25-0.29 nm) were measured on last quarter's spectra from the same spectrometer [16]; red lines read about 0.4 nm below NIST.\n"
 "CAVEATS: no Session 1 spectrum was saved, so identities are by position plus archive spectra. Band labels were matched from scanned tables and are partly inferred. 7 of 10 typed values are stored one pixel (0.25-0.29 nm) from what was instructed; cause unknown, effect -10 % to +5 %, stored values kept. Nitrogen is residual air, wall outgassing or a small leak (not flowing); the leak-up test in Session 2 separates them. CN is also used as an air-leak indicator [12].\n"
 "Full table with competing candidates and confidence: research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md.")
w, h = pic(s, "F3_channels.png", 0.4, 1.1, w=9.2)
bullets(s, 0.55, 4.25, 8.9, 1.8, [
    "F I 703.7 and 685.6 sit on N2 first-positive bands [1, 2]; F 703.7 / Ar 750.4 is the standard pair [8]",
    "336.9 and 297.7 are N2 second positive, not OH or CO [2, 3]",
    "387.2 is CN violet + N2, not CH [2, 4, 13]; 439.4 shows no SiF line [5, 6, 16]",
    "Lines are 2.4 nm wide, the 7-pixel window is 1.8-2.0 nm [16]",
], size=15, gap=5)
takeaway(s, "Argon lines are clean; F lines sit on nitrogen bands", "Sources [1-6, 8, 13, 16]")

# ---------------- 5 candidates ----------------
s = new("Endpoint candidates",
 "WHAT: Three best endpoint signals from Session 1 (about 25 series screened). Trend rule: 5 s trailing mean more than 5 noise units below a line fitted to the previous 70-10 s (needs 75 s of plasma to arm). Fixed level: single raw 0.5 s sample above 1.24 x the pre-event level, armed at 60 s or later (what PLASMICON Wait For could do).\n"
 "NUMBERS: step -24 / -23 / +54 %; noise 0.18 / 0.25 / 0.27 % (5 s mean); drift after the event -3.5 / -2.3 / +0.2 %/min (a fixed threshold on the F/Ar ratios can be reached by drift alone within 5-11 min if the clear were late).\n"
 "CAVEATS: in-sample, one run, autocorrelated noise, thresholds chosen after looking at the data; 387.2/336.9 exists only because residual nitrogen is present. Whether PLASMICON Wait For accepts a ratio of custom-named channels is untested (dry tests in Session 2). Uninformative: 297.7, 439.4 and single Ar channels.\n"
 "SOURCES: analysis/2026-12-02_session1/tables_D/, scripts_D/ [15]; actinometry [8], [14]; oxide weak-trend endpoint [9]; F falls at clear in CF4 [10], [11].")
pic(s, "F4_candidates.png", 0.4, 1.1, w=9.2)
table(s, 0.55, 4.25, 8.9, [["Signal", "Step", "Noise", "Drift after", "Use"],
    ["(703.4+685.3)/(706.9+750.6)", "-24 %", "0.18 %", "-3.5 %/min", "Trend rule"],
    ["703.4 / 706.9 [8]", "-23 %", "0.25 %", "-2.3 %/min", "Trend rule"],
    ["387.2 / 336.9", "+54 %", "0.27 %", "+0.2 %/min", "Fixed level"]], [3.4, 1.0, 1.0, 1.9, 1.6], size=14, rh=0.42)
takeaway(s, "In-sample from one run: fix thresholds before the next", "Sources [8-11, 14, 15]")

# ---------------- 6 plan ----------------
s = new("Next: Session 2 tests the hypothesis",
 "PLAN (research/EXPERIMENT_SERIES_SESSIONS_2-10.md, PID_AND_CONFOUND_CONTROL.md): Fresh oxide wafer, recipe B1 (a Save-As copy): bias off during a 2-minute timed GV1 hold, bias on under 1 s before ICP, PID off, step 15 = 2:00. "
 "Thickness removed = before minus after, mean of the five plan points of a nine-point Filmetrics map (fresh baseline, bare-Si reference).\n"
 "READ-OUT (applies only with B1): 78 nm or more removed = event was the clear (39+ nm/min); 50-78 nm = middle; under 44 nm = not the clear; 44-50 nm too close to call.\n"
 "ALSO: dry tests of PLASMICON Wait For with custom channel names (no gas, no RF; step-skip abort test first); leak-up test, 5 min, GV1 only, MECH1 on, AV2 open, AV1 closed, abort at 1e-3 Torr; row 6 -> 700.5 nm (background beside F lines), row 9 -> 451.0 nm (CO Angstrom band [3], [7]); Scope View photo at about 60 s; Filmetrics re-seat repeatability; turbo spin-down time.\n"
 "NEEDS PROFESSOR: review of B1 and the dry-test recipe; OK for the leak-up test; turbo start at about 1 mTorr (SOP Rev 5 says 0.5 mTorr, so the SOP is followed until approved); 2-3 more oxide wafers (about 5 remain); whether O2 is plumbed.")
xs = [0.5, 2.55, 4.6, 6.65]; labels = ["Dry tests +\nleak-up test", "B1 recipe:\n2:00 etch", "Nine-point\nthickness map", "Thickness\nremoved"]
for i, (x, l) in enumerate(zip(xs, labels)):
    box(s, x, 1.25, 1.85, 1.0, l, size=15, line=RED if i == 3 else K)
    if i < 3: arrow(s, x + 1.88, 1.64, 0.15)
text(s, 0.5, 2.7, 9, 0.3, "Read-out, nm removed in 2:00", size=16, bold=True, color=K)
x0, W = 0.5, 8.9; scale = W / 120.0
segs = [(0, 44, "under 44 nm\nnot the clear", WHITE, K, K), (44, 78, "44-78 nm\nmiddle", PALE, K, K), (78, 120, "78 nm or more\nthe clear", RED, RED, WHITE)]
for a, b, t, f, ln, tc in segs:
    box(s, x0 + a * scale, 3.1, (b - a) * scale, 0.95, t, fill=f, line=ln, color=tc, size=15, bold=True)
text(s, 0.5, 4.15, 8.9, 0.3, "Gap 44-50 nm is too close to call. Valid only with recipe B1.", size=13, color=G)
bullets(s, 0.55, 4.65, 8.9, 1.3, ["Also: Wait For dry tests, 700.5 nm and 451.0 nm channels [3, 7]", "Needs professor: recipe B1, leak-up test, turbo start at 1 mTorr"], size=15, gap=5)
takeaway(s, "Thickness removed in 2:00 decides if the event was the clear", "Plan: EXPERIMENT_SERIES_SESSIONS_2-10.md")

# ---------------- 7 references ----------------
s = new("References",
 "Access level of each source (the sources marked excerpt were not read in full): [1] NIST ASD query results downloaded; [2], [3] read in full (OCR); the rest are search excerpts or abstracts only, and [8] was not opened (content via the IUPAC review). Full notes: research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md (References).")
refs = [
 "[1] NIST Atomic Spectra Database, Lines query. physics.nist.gov/PhysRefData/ASD/lines_form.html",
 "[2] Lofthus, Krupenie, \"The spectrum of molecular nitrogen,\" J. Phys. Chem. Ref. Data 6, 113 (1977)",
 "[3] Krupenie, \"The Band Spectrum of Carbon Monoxide,\" NSRDS-NBS 5 (1966)",
 "[4] Brooke et al., CN A-X and B-X line lists, ApJS (2014), arXiv:1408.3828",
 "[5] SiF A-X (0,0) at 436.8 nm, J. Chem. Soc. Faraday Trans. 2, 82, 937 (1986)",
 "[6] US Patents 4,637,938 and 6,982,175 (SiF at 436.8 and 440 nm)",
 "[7] US Patent 4,493,745, OES end point detection (CO 451 nm falls at oxide clear)",
 "[8] Coburn, Chen, J. Appl. Phys. 51, 3134 (1980); content via IUPAC, Pure Appl. Chem. 57, 1265 (1985)",
 "[9] USC Nanofab OES SOP: oxide a weak trend endpoint, 704 and 750 nm. wiki.nanofab.usc.edu",
 "[10] Mogab, \"The loading effect in plasma etching,\" J. Electrochem. Soc. 124, 1262 (1977)",
 "[11] d'Agostino et al., J. Appl. Phys. 52, 1259 (1981), CF4-O2 during Si and SiO2 etching",
 "[12] US Patent 7,456,939 (CN emission as an air-leak indicator)",
 "[13] Plasma Chem. Plasma Process. (2017), CN violet overlap with N2 and N2+, doi:10.1007/s11090-017-9867-x",
 "[14] IBM, Ar emission lines for F actinometry at low RF power. research.ibm.com/publications",
 "[15] This study: Session 1 data and audit, 2026-12-02 (repo: analysis/2026-12-02_session1)",
 "[16] This study: last quarter's saved spectra, same spectrometer (line width, pixel spacing, offset)",
 "Read in full: [1]-[3]. Abstract or excerpt only: [4]-[7], [9]-[14]. Not opened: [8].",
]
b = s.shapes.add_textbox(Inches(0.5), Inches(1.0), Inches(9.0), Inches(5.9)); tf = b.text_frame; tf.word_wrap = True
tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
for i, r_ in enumerate(refs):
    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.space_after = Pt(4)
    run = p.add_run(); run.text = r_; run.font.size = Pt(12); run.font.name = "Arial"
    run.font.color.rgb = G if i == len(refs) - 1 else K; run.font.bold = False

prs.save(OUT); print("saved", OUT, len(prs.slides._sldIdLst), "slides")
