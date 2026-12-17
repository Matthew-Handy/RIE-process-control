# Weekly update deck in the Rose-Hulman template (same template/format as the ENTEK design review).
# Re-use: copy, set WEEK/DATE, edit slide content. Figures come from week02_figs/make_figs.py.
import os, copy
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = r"C:\Users\lingtg\Downloads\OE 416 - Template - Individual Design Review.pptx"
OUT = os.path.join(HERE, "Week02_2026-12-09.pptx")
FIG = os.path.join(HERE, "week02_figs")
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
        sh.text_frame.text = "Weekly update 2, December 11, 2026\nToby Ling, NE490 directed study\nLab session December 9, 2026"
text(cover, 1.0, 5.95, 8.4, 0.3, "Research skills I am developing this quarter (NE490 syllabus)", size=14, bold=True, color=RED)
bullets(cover, 1.0, 6.3, 4.1, 1.0, ["Conduct an experiment and collect data", "Analyze data", "Interpret data against hypothesis"], size=12, gap=2)
bullets(cover, 5.2, 6.3, 4.3, 1.0, ["Identify root causes of failed experiments", "Design an experiment to test it", "Find next steps from null results"], size=12, gap=2)
cover.notes_slide.notes_text_frame.text = ("Weekly update 2 (about 5 minutes). Covers lab session 2026-12-09 (second run) and its analysis. Same template as week 1. "
    "Repo: NE490 RIE/2026_Winter_Directed_Study; analysis in analysis/2026-12-09_session2/S2_ANALYSIS.md; raw exports in the repo-root 'Session 2' folder; figures from weekly_updates/week02_figs/make_figs.py. "
    "Skills on this slide were picked from the syllabus list for this week's work; confirm the choice.")

# ---------------- 2 result ----------------
s = new("Result: 91 nm removed in 2 minutes",
 "WHAT: Recipe B1 (25 sccm CF4, 5 sccm Ar, 100 W ICP, 20 W bias, fixed flows, PID off) on a 100 mm oxide wafer (W2) for exactly 120 s. Filmetrics F20, nine-point map (5 plan + 4 edge points), same order before and after, flat at the bottom. Position order is inferred from the measuring sequence.\n"
 "NUMBERS: before mean 167.0 nm (SD 3.9); after plan-point mean 76.7; removed 91.3 nm (SD 4.1, SEM 1.8; all nine points 90.4). Rate = 91.3 / 2 min = 45.6 nm/min. Local removal 85-96 nm.\n"
 "CAVEATS: one wafer, one run. Post-etch F20 fit quality was poor at some points (point 9 goodness of fit 0.795; the others were not recorded), so the rate is good to about +/-3 nm/min. Old figures (7, 12.7, about 15 nm/min) were other recipes; the 3x difference is a recipe effect, not proof of the turbo.\n"
 "SOURCES: data/2026-12-09_W2_before_after_map.csv; RF export (plasma 11:41:47 to 11:43:47 PC clock).")
pic(s, "G1_result.png", 0.45, 1.15, w=9.1)
takeaway(s, "45.6 nm/min. The film did not clear (76 nm left)", "Source: Filmetrics F20 nine-point maps, 2026-12-09")

# ---------------- 3 conditions ----------------
s = new("A much cleaner run than Session 1",
 "WHAT: Process pressure and CF4 flow after ICP on, Session 2 (red) against Session 1 (grey). Session 2 data are from exports of the PLASMICON graphs (the data log itself was not recording, see slide 6).\n"
 "NUMBERS: pressure during plasma 7.27 mTorr mean, SD 0.33 (range 6.3-8.0); Session 1 mean 8.3 and drifting. CF4 25.1 sccm and Ar 5.6 sccm flat for the whole run (Session 1: both flows rose 20 % as the PID worked). Bias and ICP started in the same second: no bias-only phase (Session 1 had 166 s). The 2-minute GV1 hold before ignition worked: pressure approached 8 mTorr from below and was held to about 1 mTorr.\n"
 "CAVEATS: the RF 'forward power' export is the setpoint (exactly 100 W and 20 W), not a measurement; photos showed about 95 and 15-16 W. DC bias was not recorded. The pressure screen reading of 7-7.3 mTorr was right; an earlier misread of a graph photo (3.5-4) is corrected.\n"
 "SOURCES: Session 2 exports (pressure, gas, RF); Session 1 tables/aligned_1s.csv.")
pic(s, "G2_conditions.png", 0.35, 1.1, w=6.0)
text(s, 6.5, 1.2, 3.1, 0.3, "Session 2 vs Session 1", size=17, bold=True, color=RED)
bullets(s, 6.5, 1.6, 3.1, 4.2, ["Pressure 7.3 mTorr, steady (+/-0.3)", "Gas flows flat, PID off", "No bias-only phase", "Plasma exactly 120 s", "All 12 OES channels live (two were dead in Session 1)"], size=15, gap=8)
takeaway(s, "Two Session 1 unknowns are gone: PID drift and bias-only time", "Source: PLASMICON graph exports, 2026-12-09")

# ---------------- 4 OES ----------------
s = new("OES: no step before the film clears",
 "WHAT: Four OES channel ratios to the Ar 750.6 line (an Ar line is used as the reference), normalised to the value 30 s after ICP on, 3 s smoothing, from the OES disk log (1.5 s rows). Wavelengths are window positions as set in OES Capture; identities are not confirmed (no spectrum saved).\n"
 "NUMBERS: after +60 s, SiF 439.4 / Ar -23 %/min, CO 451.0 / Ar -24 %/min, CH 387.2 / Ar -17 %/min, F 703.4 / Ar +4 %/min. Largest 6 s step after +30 s: 6.8 %, common to three channels (wobble). Session 1 event: F down 13-23 %, CH up 54-60 %, abrupt.\n"
 "MEANING: the Session 1 step is absent in 0-120 s, as expected if the film has not cleared. The smooth drift (products down, F up) is the direction expected as less oxide is etched, but it cannot be separated from chamber conditioning with one run. Absolute counts differ from Session 1 by up to 1.7x; only ratios are comparable. The 337 nm channel is half of Session 1.\n"
 "SOURCES: Session 2/OES_2026-12-09_S2_RUN1.csv.")
pic(s, "G3_oes.png", 0.4, 1.15, w=9.2)
takeaway(s, "Slow drift only. The Session 1 step did not appear before 120 s", "Source: OES log 2026-12-09 (1.5 s)")

# ---------------- 5 consistency ----------------
s = new("The rate fits the Session 1 event",
 "WHAT: Time for each wafer to clear at the measured 45.6 nm/min, with the Session 1 event window (188-226 s after ICP on) shaded.\n"
 "NUMBERS: Session 1 wafer 148.6 nm / 45.6 nm/min = 196 s, inside the 188-226 s window and near its start. Session 2 wafer 168 nm would clear at about 221 s; the run stopped at 120 s.\n"
 "CAVEATS: this is agreement, not proof: one rate, one event. Session 1 had a 166 s bias-only phase that may have etched a few nm first (earlier clear), and a different seasoning state. Assumes a constant rate; the OES product signals fall during the run, so a slowing rate is possible, though Session 1 (clear by about 190 s) argues against a large slowdown if its event was the clear.\n"
 "SOURCES: S2_ANALYSIS.md section 3; Session 1 audit.")
pic(s, "G4_consistency.png", 0.45, 1.2, w=9.1)
bullets(s, 0.55, 4.6, 8.9, 1.3, ["Same rate predicts the Session 1 clear at 196 s", "Supports: the Session 1 event was the oxide clear", "Not proven: one run, one event"], size=17, gap=6)
takeaway(s, "Consistent with the Session 1 event being the clear", "Source: S2_ANALYSIS.md; Session 1 audit")

# ---------------- 6 lessons ----------------
s = new("What went wrong and what it taught",
 "LOGGING: the PLASMICON data log was not recording. The green button on the Graphs page is a start/stop toggle (tooltip 'Start/Stop recording to log file'), so no DATALOG file exists for 12-09 and the 12-02 file was not modified. Recovered by right-click export of each graph to the clipboard (1 s samples, 1-hour window), saved as text on the USB. Fix: press the button before Run and check the file grows (checklist updated; CLAUDE.md corrected).\n"
 "LEAK-UP: GV1 closed 11:30:24 from 1.01e-4 Torr; pressure rose linearly at 1.29e-4 Torr/s (7.7 mTorr/min): 1 mTorr after about 8 s, 8 mTorr at 11:31:30; recovered to 1e-4 within 2 min of reopening. Assuming 20 L that is about 0.003 sccm, 1e-4 of the process flow. A linear rise cannot separate a leak from outgassing; base pressure was still falling slowly. The 5-minute test with a 1e-3 abort cannot work as written (aborts in about 10 s).\n"
 "PUMP-DOWN: about 72 min from the roughly 10:17 start to 1e-4 Torr, about 10 min slower than Session 1 (61 min); pressure crept near 1e-2 Torr for about 30 min. Turbo spin-down about 2:45 (student-reported). Dry test D3 skipped for time.")
table(s, 0.55, 1.3, 8.9, [["Issue", "What we found", "Fix next time"],
    ["Data log off", "Green button is a toggle; no file", "Press it, check file grows"],
    ["Leak-up test", "Rises 7.7 mTorr/min, linear", "Not a concern for etching; use a shorter test"],
    ["Pump-down", "72 min to 1e-4 Torr (S1: 61)", "Record MECH1 and turbo start times"],
    ["Post-etch F20 fits", "Point 9 fit 0.795, others unrecorded", "Write down every fit"]], [2.0, 3.6, 3.3], size=14, rh=0.62)
takeaway(s, "No data lost: the graph exports recovered the whole run", "Source: Session 2 exports, 2026-12-09")

# ---------------- 7 next ----------------
s = new("Next: re-run the same wafer to test the clear",
 "PLAN: Re-run W2 (about 77 nm left) with the same B1 conditions for 3:30-4:00 so both the predicted clear and the Session 1 window are covered (needs a duration edit with Save As and the professor's OK for the longer run). Start the data log first. Then a nine-point F20 map in the same order, with a goodness-of-fit for every point.\n"
 "PREDICTION: at 45.6 nm/min the remaining 77 nm clears at about 101 s (91-119 s across the nine points, so the OES change should be a ramp of about 30 s, not a step). If the Session 1 signature (F down, CH 387.2 up) appears at 90-120 s, it is the clear. If it appears only at 188-226 s regardless of film, it is a time or chamber effect and none of the OES changes is validated. No event by 240 s: slow rate or wrong channel.\n"
 "AFTER THAT: pick one or two ratios, a rule such as 'arm at +60 s, trigger at half the step', test on a fresh oxide wafer, then PR on oxide. Test PLASMICON Wait For with custom channel names (untested).\n"
 "NEEDS PROFESSOR: longer run; leak-up test wording; recipe B1 review; turbo start at about 1 mTorr (SOP Rev 5 says 0.5).")
pic(s, "G5_next.png", 0.7, 1.1, w=8.6)
bullets(s, 0.55, 4.7, 8.9, 1.3, ["Clear inside 91-119 s: the Session 1 event is the clear", "Event only near 188-226 s: time effect, not the clear", "Then: pick a ratio and test it on a fresh wafer"], size=17, gap=6)
takeaway(s, "A second run on the same wafer decides the hypothesis", "Prediction: S2_ANALYSIS.md section 7")

prs.save(OUT); print("saved", OUT, len(prs.slides._sldIdLst), "slides")
