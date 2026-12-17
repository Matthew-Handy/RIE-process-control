"""Builds lab_sessions/SESSION_3_LAB_PLAN_2026-12-16.pdf (Rose-Hulman styling)."""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle as PS
from reportlab.lib.units import inch
from reportlab.platypus import Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Table, TableStyle

W = Path(__file__).resolve().parents[2]
OUT = W / "lab_sessions/SESSION_3_LAB_PLAN_2026-12-16.pdf"
RED, INK, GREY, RULE, PALE = [colors.HexColor(c) for c in ("#B50938", "#171717", "#666666", "#D8D8D8", "#F1F1F1")]
F = dict(fontName="Helvetica", textColor=INK)
body = PS("b", fontSize=9.6, leading=12.6, spaceAfter=5, **F)
step = PS("s", fontSize=9.3, leading=11.9, **F)
small = PS("sm", fontSize=8.7, leading=10.9, **F)
head = PS("hd", parent=small, fontName="Helvetica-Bold", textColor=RED)
cap = PS("c", fontName="Helvetica", fontSize=8.3, leading=10.3, textColor=GREY, spaceAfter=5)
title = PS("t", fontName="Helvetica-Bold", fontSize=21, leading=25, textColor=RED, spaceAfter=2)
sub = PS("su", fontName="Helvetica", fontSize=9.8, leading=13, textColor=GREY, spaceAfter=7)
h1 = PS("h", fontName="Helvetica-Bold", fontSize=12.5, leading=16, textColor=RED, spaceBefore=8, spaceAfter=3, keepWithNext=1)
call = PS("ca", parent=body, backColor=PALE, borderPadding=(5, 7, 5, 7), spaceBefore=5, spaceAfter=10)
P = lambda t, s=body: Paragraph(t, s)
w = 7.1 * inch

def table(rows, widths):
    t = Table([[P(c, head if r == 0 else small) for c in row] for r, row in enumerate(rows)],
              colWidths=[x * inch for x in widths], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), PALE), ("LINEBELOW", (0, 0), (-1, 0), 1, RED),
        ("LINEBELOW", (0, 1), (-1, -1), .4, RULE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    return t

class Box(Paragraph): pass
def checks(items):
    from reportlab.graphics.shapes import Drawing, Rect
    def sq():
        d = Drawing(9, 9); d.add(Rect(0.5, 0, 8, 8, strokeColor=RED, fillColor=None, strokeWidth=.9)); return d
    t = Table([[sq(), P(i, step)] for i in items], colWidths=[.22 * inch, w - .22 * inch])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (0, -1), 3), ("TOPPADDING", (1, 0), (1, -1), 1.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
    return t

def page(c, d):
    c.saveState(); X, Y = letter; L = .7 * inch
    c.drawImage(str(W / "handoff/rh_logo.jpg"), L, Y - .6 * inch, width=1.75 * inch, height=.287 * inch)
    c.setFont("Helvetica", 8); c.setFillColor(GREY); c.drawRightString(X - L, Y - .48 * inch, "Session 3 lab plan")
    c.setStrokeColor(RED); c.setLineWidth(1.6); c.line(L, Y - .71 * inch, X - L, Y - .71 * inch)
    c.drawString(L, .42 * inch, "NE490 directed study, FLRIE300-C. Replaces the Dec 15 Session 3 plan and packet. SOP safety rules win over this sheet.")
    c.drawRightString(X - L, .42 * inch, str(d.page)); c.restoreState()

s = [P("Session 3: etch W2 all the way through", title),
P("One run, about 3 hours. Reviewed December 16, 2026 against the raw data, SOP Rev 5 and the tool manual.", sub),
P("<b>The question:</b> was the plasma change we saw in Session 1 really the oxide clearing?", body),
P("W2 has about 77 nm of oxide left, half of Session 1's film. If the change marks the clear, it should show up much "
  "earlier this time, around <b>85-135 s</b>. If it's just something the chamber does after a few minutes, it should "
  "show up late again, after about 189 s. So we run long enough to see both.", body),
P("<b>The run:</b> same recipe as December 9 (B1), same wafer (W2), one change: the etch step goes from 2:00 to <b>5:00</b>. "
  "The timer stops it. Don't stop it yourself because of something on the graph. W2 is a throwaway after this; the run "
  "will etch into the silicon.", call),
P("What I changed from the December 15 plan", h1),
table([["Dec 15 plan", "Now", "Why"],
["Etch 4:30", "<b>5:00</b>", "Timed from gas-on instead of plasma-on, the Session 1 change would land at 234-277 s. A 4:30 run ends in the middle of that."],
["Gas manifold not spelled out", "<b>First step</b>", "Every handle is left OFF. Without CF4 on channel 4, the run is wasted."],
["\"Check the log advances\"", "<b>Exact steps</b>", "Nothing recorded on December 9 because the log button was never switched on."],
["Pump on at minute 30, no slack", "<b>Pump on by 0:35, with a fallback</b>", "Both earlier sessions started the pump about an hour after arriving. The SOP needs 3e-4 Torr, not 1e-4, so you can go early if you're late."],
["No usable way to stop early", "<b>Stop steps on page 3</b>", "Neither the SOP nor the manual says the recipe's Stop button turns the RF off."],
["451/420 ratio study, three trigger rules, silicon-loss worksheets", "<b>Dropped for today</b>", "All of it can be done later from the saved files. None of it changes the run."],
["New student measures wafers", "<b>Clock and pressure</b>", "They joined for process control."]], [1.95, 1.65, 3.5]),
P("What held up: re-etching W2 is the right run, the rate is right (about 45 nm/min), and so is the 91-119 s clear time it predicts. "
  "My 85-135 s is wider because the rate could shift and the spots don't all clear together.", PS("x", parent=body, spaceBefore=6)),
P("Clock", h1),
table([["From arrival", "Do", "If you're late"],
["0:00-0:35", "Gas, chiller, quick W2 map, load", "Skip the full map. Measure center and top edge only"],
["<b>0:35</b>", "<b>Mechanical pump on</b>", "This one sets the rest of the day"],
["0:35-1:40", "Pump down. Build the recipe, set up logging and OES meanwhile", "At 1:40, run if vacuum is 3e-4 Torr or lower"],
["1:40-1:50", "Run (gas 2:20, plasma 5:00)", "<b>Not started by 2:00? No plasma today.</b> Save W2"],
["1:50-2:25", "Save data, purge, stop turbo, vent, unload", "Never rush this part"],
["2:25-3:00", "Measure W2, copy files, shut down", "Measure W2 before copying graphs"]], [1.05, 3.3, 2.75]),
PageBreak(),
P("1. Set up (0:00-0:35)", h1), checks([
"Chiller on at 20 C. Water flow above 2.0 L/min, temperature 17-28 C.",
"Gas room: open Ar, CF4 and N2 tank valves a quarter turn. H2 stays closed. Don't touch the regulators.",
"<b>Manifold: channel 1 = Ar, channel 4 = CF4, N2 vent on, everything else OFF. Take a photo.</b>",
"Alarms page: ACK ALL ALARMS. If a WATER alarm is active, fix that before anything else.",
"F20: fresh baseline, then a bare silicon wafer, then W2 at the same nine spots in the same order as December 9 (flat toward you). "
"Write the fit number for every spot. Last time the top edge fit was poor (0.795)."]),
P("2. Load and pump (pump on by 0:35)", h1), checks([
"Check AV1, AV2 and GV1 are closed and the turbo is off (only POWER lit, display says LEVITATION). Unscrew the RF cable. Loosen the latch.",
"Gas screen: Open Vent Valve, lift the lid, Close Vent Valve. W2 on the chuck, flat the same way as December 9. Lid down, latch finger tight.",
"Start MECH1 and write the time. Open AV1 and AV2 fully.",
"Wait for Process Pressure = 5E-4 Torr (about 32 min in Session 1). Then, in this order: <b>close AV1 fully, open GV1 fully, press the green turbo START</b>.",
"Any odd noise or warning light: press turbo STOP, close GV1, get staff.",
"When NORMAL lights, open the gauge isolation valve (the alarm is expected). Screw the RF cable back on.",
"Write the times you reach 3e-4 and 1e-4 Torr. Past runs: 3e-4 at 42-55 min after pump start, 1e-4 at 61-73 min. Skip the leak test."]),
P("3. While it pumps", h1), checks([
"<b>Recipe.</b> Open <b>b1_sIo2_fixedflow_2min</b>. <b>Save As</b> B1_S03_W2_5min. Edit, double-click step 15 \"Do process\", change 02:00.00 to "
"<b>05:00.00</b>, save the copy. Reopen it, check the name has no *, and compare every row with the table on page 3. Photograph steps 0-24. "
"We never saw steps 18-24 of B1, so look at those closely.",
"<b>PLASMICON log.</b> Graphs page: check the Log File name. If it still shows an old date, click it and type DATALOG_ plus today's date. Press the green "
"record button. Wait a minute, copy the file from <i>Documents\\Spectro logs\\SiOx Etch Stop Testing\\Wafer 2</i> and open the copy. <b>The last row should be from "
"the last minute.</b> If not, press the button again and recheck. The original can show 0 KB; that's normal.",
"<b>OES Capture.</b> With the chamber dark: Start Scan, Get Background, keep both Subtract boxes ticked. Same exposure and scans as December 9; photograph Scan Setup. "
"Don't rename or reorder channels. In Edit > Channel Log Setup, set a new log file name (S3 Run 1), 1000 ms, Enable Logging. Start Scan again and check all 12 rows show numbers.",
"<b>PID photo</b> (new student): Gas screen, gear icon by Pressure Control. Photograph Gain, Integral, Derivative, Deadband and MFC Selection. "
"Press <b>Cancel</b>, never OK."]),
P("W2 thickness (spots in the order you measured, flat toward you)", h1),
table([["Spot", "Dec 9 (nm)", "Predicted clear (s)", "Before (nm, fit)", "After (nm, fit)", "Clear?"]] + [[a, b, c, "", "", ""] for a, b, c in [
("1 Center", "75.8", "100"), ("2 Left", "76.1", "98"), ("3 Left edge", "77.6", "104"), ("4 Right edge", "74.8", "98"), ("5 Right", "76.5", "108"),
("6 Bottom", "82.3", "109"), ("7 Bottom edge", "84.5", "119"), ("8 Top", "73.0", "91"), ("9 Top edge", "69.1 (poor fit)", "91")]], [1.15, 1.15, 1.35, 1.3, 1.3, .85]),
PageBreak(),
P("4. Right before Run", h1), checks([
"Vacuum Pressure at 1e-4 Torr or lower (3e-4 is the limit if you're late). Then <b>close the gauge isolation valve</b>.",
"Gas screen: Pressure Control is <b>off</b>. ICP and Biasing screens: both outputs off, RF Pulsing off. Substrate at 40 mm.",
"Recipe title reads B1_S03_W2_5min, no *. Both logs still running. ACK ALL ALARMS. Water above 2.0 L/min. GV1 fully open."]),
P("5. Run", h1), checks([
"Press Run and write the PC time. Gas settles in about 20 s, then step 8 starts a 2:00 countdown with no plasma.",
"During that countdown, close GV1 slowly until Process Pressure reads <b>8.0 mTorr</b> (8.0E-3 Torr; 7.5-8.5 is fine). Finish by 1:30 into the countdown, then don't touch it. "
"<b>The plasma starts when the countdown ends, ready or not.</b> If you're outside 7-9 mTorr with 15 s left, stop the recipe (below).",
"Plasma on: write the time. Pressure usually dips to about 7 mTorr. Leave it.",
"First minute: 703.4 and 685.3 nm in OES Capture should read roughly 2,000-4,000 counts. Near zero means no CF4; stop the run.",
"At 0:30 and 4:00, photograph the Biasing screen (DC bias isn't logged) and write down pressure and both flows.",
"Watch water flow and reflected power. Reflected above 15 W: stop the run.",
"At 5:00 the recipe shuts off by itself. Check both RF at 0 W, flows 0, VE01 and VE04 closed, Pressure Control off."]),
KeepTogether([P("If you need to stop early", h1),
P("<b>Plasma on:</b> ICP screen, disable RF output. Biasing screen, disable RF output. <i>Then</i> Recipe Stop. Gas screen: flows to 0, close VE01 and VE04.<br/>"
  "<b>Still in the countdown:</b> Recipe Stop first, then check both RF outputs are off, then flows to 0 and close the valves.<br/>"
  "Don't use Pause or type a step number; neither has been tested here. For a real emergency, hit the emergency stop.", call)]),
P("Recipe check", h1),
table([["Steps", "Should read"],
["0-6", "VE04 open, VE01 open, MFC01 = 5, MFC04 = 25, wait for MFC01, bias power = 20 W, wait for MFC04"],
["7, 8", "Bias output <b>FALSE</b>; wait <b>02:00.00</b> (set GV1 now)"],
["9, 10", "Bias output TRUE; PID Enable <b>FALSE</b>"],
["11-14", "ICP auto tune TRUE, bias auto tune TRUE, ICP power = 100 W, ICP output TRUE"],
["<b>15</b>", "<b>Wait 05:00.00, \"Do process\" (the only change)</b>"],
["16-18", "ICP output FALSE, bias output FALSE, PID Enable FALSE"],
["19-24", "MFC01 = 0, MFC04 = 0, wait for both to reach 0, VE01 closed, VE04 closed"]], [.8, 6.3]),
P("If steps 16-24 don't match, don't run until you've worked out why. Those are what turn everything off.", PS("y", parent=body, spaceBefore=5)),
PageBreak(),
P("6. What to watch", h1),
P("Use <b>OES Capture</b>. On December 9 the exported PLASMICON graph had no data for either fluorine channel. Time everything from plasma on and ignore the first 60 s. "
  "You're looking for <b>both fluorine channels falling while 387.2 nm rises</b>, over about 40 s. On December 9, with no clear, they did the opposite: fluorine crept up and 387.2 fell.", body),
P("<b>Write down 703.4, 685.3 and 387.2 from the table at 70 s, then every 30 s.</b> It counts as a real change if 703.4 drops at least 15 % below its 70 s value (about 375 counts) <i>and</i> 387.2 rises at least 30 % above its lowest value, and both last 30 s or more.", body),
Image(str(W / "analysis/2026-12-16_plan_review/fig2_what_to_watch.png"), width=3.85 * inch, height=3.85 * inch * 1600 / 1410),
P("Orange is a guess: Session 1's change moved onto December 9's trace. The spots on W2 clear at different times, so the real one may be smaller and more gradual.", cap),
P("7. What the result means", h1),
table([["You see", "It means", "Session 4"],
["Change at 85-135 s, wafer clear", "Strong support that this signal marks the clear", "Fresh oxide wafer. Write the predicted clear time first (about 220 s at 168 nm), run about 5:30"],
["Nothing early, change after 189 s, wafer clear", "Probably the chamber, not the film", "Bare silicon, 5:00. Does it happen with no oxide?"],
["Change at 135-189 s, or two changes", "Can't tell. A slower etch could look like this", "Bare silicon, 5:00"],
["No change, wafer clear", "Can't tell. These channels may not see the clear on this recipe", "Fresh oxide wafer with full spectra saved"],
["Oxide left after 5:00", "The etch was much slower than December 9", "Check pressure, DC bias and gas, then a fresh oxide wafer"]], [2.15, 2.6, 2.35]),
PageBreak(),
P("8. Shut down and unload", h1), checks([
"<b>Export the OES Trend View right away</b> (right-click, export to clipboard, paste in Notepad, save). It only holds about 30 min. Then stop the OES log.",
"Chamber purge: open VE01, MFC01 to 50 sccm for <b>3 min</b>, then 0, close VE01.",
"CF4 line purge: manifold channel 4 to <b>Ar</b>, open VE04, MFC04 to 50 sccm for <b>5 min</b> (the SOP's time when powering down), then 0, close VE04.",
"Close GV1. <b>Leave AV2 open and MECH1 running.</b> Press turbo STOP and time it. It took about 2:45 to brake last time, but go by the display: wait until only POWER is lit and it says LEVITATION.",
"Turbo fully stopped: close AV2, stop MECH1. Check AV1 is closed.",
"Check RF is 0 W, flows are 0, gas valves are closed and Pressure Control is off. Unscrew the RF cable and <b>loosen the latch</b>. Open Vent Valve, lift the lid, Close Vent Valve, take W2 out, lid down.",
"The SOP contradicts itself on when to close AV2. This order follows its stricter safety section (2.2)."][:-1]),
P("The SOP contradicts itself on when to close AV2. This order follows its stricter safety section (2.2).", cap),
P("9. Measure W2", h1), checks([
"Look first and take a photo. Bare silicon is plain grey; leftover oxide shows color.",
"F20: fresh baseline, bare silicon, then the same nine spots with fit numbers. <b>The F20 can't be trusted below about 15 nm</b>, so \"0.0\" isn't proof of clear by itself. "
"Call a spot clear if it looks like bare silicon and reads the same as the bare silicon wafer.",
"Write down whether each spot is clear <b>before</b> you study the OES graph, so the graph doesn't sway you."]),
P("10. Before you leave", h1), checks([
"USB: PLASMICON log, OES log, Trend export, and all four PLASMICON graphs (Pressure, RF, Gas, OES) as backup. The graphs only hold about an hour. Open each file and check it covers the whole run.",
"Manifold handles all OFF. Close the tank valves nobody else is using. Chiller off. Crop the login sticker out of any photo you share."]),
P("Write these down (tool PC clock)", h1),
table([["Item", "Value", "Item", "Value"]] + [[a, "", b, ""] for a, b in [
("Pump on", "Plasma on"), ("Turbo START", "Plasma off"), ("3e-4 Torr", "Pressure at 0:30 and 4:00"), ("1e-4 Torr", "DC bias at 0:30 and 4:00"),
("Run pressed", "Change starts / ends (s)"), ("Pressure at end of countdown", "Turbo STOP / stopped")]], [1.95, 1.5, 2.15, 1.5])]
SimpleDocTemplate(str(OUT), pagesize=letter, leftMargin=.7 * inch, rightMargin=.7 * inch, topMargin=.85 * inch,
    bottomMargin=.7 * inch, title="Session 3 lab plan", author="NE490 directed study").build(s, onFirstPage=page, onLaterPages=page)
