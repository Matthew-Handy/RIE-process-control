# Literature review: OES endpoint detection for CF4/Ar etching of SiO2 on the FLRIE300-C

Written 2026-12-01. Audience: you, before the first Winter session. Plain language on purpose.

`ARCHIVE/` means `C:/Users/lingtg/Desktop/NE490 RIE/RIE_OES_SOP_Fall_Archive/` (read-only).

## 0. How much to trust this review

The web sources are mostly patents, and many were seen only as search snippets or abstracts. Each source below says how it was checked:

| Label | Meaning |
|---|---|
| read in full | The whole document was read |
| read by the analyst | The analysis pass reported reading the document itself (manuals, papers and data in the archive); for this write-up only the sections cited were re-read or re-computed |
| helper read | A search helper opened the page and summarised it; not re-read line by line |
| abstract / snippet / search summary | Only the abstract or a search-result excerpt was seen |
| recall | From general knowledge; not looked up this session |

Nothing here was tested on the tool. Where a source's number is quoted, it is that source's tool and chemistry, not ours. The claims table in section 4 gives a verdict for each claim that matters.

## 1. The five findings that change the plan

1. **An oxide wafer may put slow interference waves ("fringes") into every OES channel.** The fibre looks down at the wafer through the lid. Light from the plasma reflects off the oxide, and the reflection strength rises and falls as the oxide thins. The tool manual itself describes using this to measure etch rate (p. 42). If the waves are real on this tool, they disturb every line ratio. They are also a possible endpoint signal that is bigger than any chemistry change the sources report. Evidence from last quarter is mixed (section 3.2).
2. **The 7 versus 15 nm/min comparison is not like-for-like.** The only measured rate in the archive (7.65 nm/min) is a CF4/H2/Ar recipe at 200 W and 30 mTorr with bias off. The baseline recipe's historical values run from 4 to 20.9 nm/min. About 15 nm/min is inside that range.
3. **Nitrogen was in the chamber, and in the one H2 run it dominated the spectrum.** That run's traces and rate were taken while the gas mixture was changing.
4. **The usual visible CO lines overlap argon lines on this spectrometer.** CO band heads at 451.1, 519.8 and 561.0 nm are each within about 1 nm of an argon line. The archived spectra show lines about 2.5 nm wide, so these cannot be separated. No line assignment is settled until an oxide wafer is compared with a bare silicon wafer.
5. **The baseline plasma is dim.** At 100 ms exposure the fluorine and CO lines are at noise level. Exposure must go up before any chemistry line is usable.

## 2. Sources, ranked by usefulness to this project

| Rank | Source | What it is | How checked | What we take from it |
|---|---|---|---|---|
| 1 | Plasmionique FLRIE300-C Operation Manual, `ARCHIVE/Manuals&Literature/0104_RoseHulman_FLRIE300C_Operation-Manual (1).pdf` | The tool's own manual | read by the analyst; key sections re-read this session | Fibre is in the lid; reflectometry use (p. 42); only CH1..CH10 reach recipes (p. 42); data logger (p. 43); upstream PID pressure control (pp. 39, 56); Wait For step types and expression operators (pp. 50 to 53); pump-down notes (pp. 54, 55) |
| 2 | OES Capture User Manual (2014), `ARCHIVE/Manuals&Literature/OES Capture - User Manual.pdf` | Spectrometer software manual | read by the analyst; key sections re-read this session | Trend graph holds 3,600 points; channel window and mode; background must be retaken when exposure changes; saturation threshold; disk log format |
| 3 | Last quarter's raw spectra and logs in `ARCHIVE/Wafer_1_data/` and `ARCHIVE/Lab 3/analysis_generated/extracted/Wafer 2/` | Our own data (not literature) | read by the analyst; spectra re-computed this session | Actual line positions and strengths on this tool; nitrogen contamination; line width |
| 4 | K. D. Mackenzie et al., "Recent Developments in Real-Time Thickness Control of Plasma Deposited Thin Film Dielectrics Using Optical Emission Interferometry", CS MANTECH 2013, `ARCHIVE/Manuals&Literature/` | Conference paper the manual cites | read by the analyst | Plasma light reflected from the wafer gives thickness fringes. Note: it is a Plasma-Therm deposition tool measuring nitride, not an oxide etcher. |
| 5 | US5290383, https://patents.google.com/patent/US5290383A/en | Patent on oxide endpoint by CO emission | helper read | CO falls at oxide clear; argon masks CO near 482 nm; it recommends CO lines at 210 to 236 nm; fluorine lines "changed little" at endpoint |
| 6 | US6190927, https://patents.google.com/patent/US6190927 and US6969619, https://patents.google.com/patent/US6969619 | Patents on endpoint algorithms | helper read, partial | Ignore an initial period, normalise to an early window, smooth, threshold on level or slope, require persistence, cap with a maximum time |
| 7 | USC Nanofab OES SOP, https://wiki.nanofab.usc.edu/images/e/e2/OES_SOP.pdf (text copy in `ARCHIVE/analysis/reports/reference_oes_sop_extracted.txt`) | A university SOP for OES endpoint on an Oxford ICP | read in full | A worked example of F 703.7 / Ar 750.4 endpointing with Oxford's algorithm settings. Different chemistry (CHF3/Ar). Its two calibration points conflict. |
| 8 | Francis et al. 1998, https://www.epjap.org/10.1051/epjap:1998266 ; AVS 2019 paper PS-WeA3, https://www2.avs.org/symposium2019/Papers/Paper_PS-WeA3.html | Argon actinometry studies | search summary; helper read | Use Ar 750.4 as the reference line. Ar 811.5 is fed from long-lived argon states and does not track the same way. |
| 9 | US4493745, https://patents.google.com/patent/US4493745 ; US7746473, https://patents.google.com/patent/US7746473 ; Goodlin et al., AVS 2000 abstract PS1+MS-WeA10, https://www2.avs.org/symposium2000/Papers/Paper_PS1+MS-WeA10.html | CO endpoint; low open-area endpoint | helper read; abstract | CO endpoint works in principle. Minimum open area for single-line OES varies from 30% to under 1% depending on the tool. |
| 10 | Lee et al. 1999, https://link.springer.com/article/10.1023/A:1021699826946 ; Agarwal and Kushner 2008; Klimecky et al.; Schaepkens et al. (no links recorded for the last three) | Chamber-wall (seasoning) studies | search summary; as cited by the analysis, not re-checked | Wall condition changes radical densities and etch rate. The one oxide number: 5,300 to 6,000 Å/min drift with wall polymer, about 12%. The others are chlorine/polysilicon studies. |
| 11 | US12046522, https://patents.google.com/patent/US12046522 | Patent on reference-run subtraction | helper read | Subtract a reference run's trace from the patterned run's trace to pull out a small signal |
| 12 | US5310454, https://patents.google.com/patent/US5310454 | Patent on H2 addition for selectivity | snippet | H2 can raise oxide-to-silicon selectivity. Reactor-dependent. |
| 13 | US4328068, https://patents.google.com/patent/US4328068 ; US7456939, https://patents.google.com/patent/US7456939 ; US6716302, https://patents.justia.com/patent/6716302 | Interferometric endpoint; CN band as an air-leak indicator; pressure control | search summary; snippet | Background support for claims 14, 8 and 10a in section 4 |
| not reviewed | `ARCHIVE/Manuals&Literature/OES_diagnostics_as_a_universal_technique_to_contro.pdf` | A paper already in the archive | not read in this pass | Read it before week 3 |

Gap to note: there are no peer-reviewed papers in this list on CF4/Ar oxide endpoint in a small research ICP. The patent claims are vendor claims, not independent measurements.

## 3. Findings by topic

### 3.1 Which emission lines for SiO2 in CF4

How chemistry endpoint works: while oxide is etching, the oxygen in SiO2 leaves as CO. When the oxide is gone, the CO emission drops and the fluorine that was being used up rises slightly.

- **CO falls at clear.** Three patents agree (US4493745, US5290383, US7746473). They do not agree on which CO line: 451, 483.5, 519.6 or 519.8 nm.
- **Argon overlaps the visible CO lines.** US5290383 says so, and our spectra agree. In the baseline spectrum the region near 483.5 nm is at noise level; the nearest real peak is at 488.0 nm, which is an argon ion line [recall for the line identity].
- **The deep-UV CO lines (210 to 236 nm) do not reach our spectrometer.** The baseline spectrum shows 30 counts or fewer there. Refuted for this tool.
- **CO at 297.7 nm** is the one CO candidate that is clear of argon. In the nitrogen-rich Lab 3 run it sat next to nitrogen bands, so it is untested in a clean plasma.
- **The CO band at 608 nm** is 4.8 nm from the nearest argon line, so it could be separated. Untested.
- **F 703.7 / Ar 750.4 "falling to 95%"** comes from the USC SOP. It is weak evidence for us: different gas (CHF3/Ar), different tool, and its own table conflicts (full clear at 94.3%, but 304 nm of oxide left at 93%). US5290383 says the fluorine lines "changed little" at oxide endpoint. In Lab 3 our F/Ar ratio fell about 37% with half the oxide still on the wafer.
- **"SiF 439.6"** coincides with an argon ion line near 440.0 nm [recall]. Undecided.

How big a chemistry step to expect here [inferred, rough arithmetic]: at 15 nm/min, a 100 mm oxide wafer releases roughly 0.2 sccm of oxygen into 30 sccm of feed gas, under 1%. The large quartz window of the ICP source above the wafer also etches and also releases oxygen. Expect a CO step of a few percent at best.

### 3.2 Interference fringes from the wafer

How it works: plasma light that bounces off the wafer passes through the oxide twice. As the oxide thins, the reflected light goes through bright and dark cycles. One full cycle corresponds to a thickness change of wavelength / (2 × refractive index).

| Channel wavelength | Oxide removed per fringe | Fringe period at 15 nm/min | Fringes in 300 nm of oxide |
|---|---|---|---|
| 297.5 nm | about 100 nm | about 6.7 min | about 3 |
| 420 nm | about 143 nm | about 9.5 min | about 2.1 |
| 750 nm | about 258 nm | about 17 min | about 1.2 |

[inferred from thin-film optics with n of about 1.47; the same physics as the Filmetrics]

What would prove it:

- On an oxide wafer, bumps and dips arrive at different times in different colours, in the ratio above. Blue cycles faster than red.
- On a bare silicon wafer there are none.
- When the oxide is gone the waves stop. Each colour should settle at the top of its cycle, because bare silicon reflects more than oxide-coated silicon at any thickness [inferred].

Evidence so far (one data set, Lab 3): Ar 430 nm passed a minimum near minute 11 and rose 6% while Ar 750 fell 15%, and a model puts the 430 nm minimum at minute 11 to 12. Against: Ar 750 and 811 peaked at minute 12 to 13, where the model predicts minutes 7 and 4, and Run B's 811 nm trace fell and stayed flat. The Lab 3 gas mixture was also changing (nitrogen). Verdict: plausible, unproven.

Why it matters either way:

- If real, a ratio of a blue line to a red line will wander on oxide for reasons unrelated to chemistry. That would explain "drift". Rough size [inferred from textbook thin-film formulas with refractive indices from memory, not looked up]: bare silicon reflects about 45% at 420 nm and about 33% at 750 nm; silicon under the worst-case oxide thickness reflects about 17% and about 8%. If the fibre sees the plasma directly plus its reflection in the wafer, each channel could swing by up to roughly 20% peak to peak. That is an upper bound; the wafer does not fill the fibre's whole view.
- If real, counting fringes gives the etch rate during the run, even on a run that clears. And the end of the waves is an endpoint signal.
- Ratios of two lines of nearly the same colour (for example F 703.7 over Ar 706.7) cancel the fringes and leave the chemistry.

### 3.3 Resist-masked oxide and low open area

- With resist on the wafer, only the open area releases CO. Sources put the minimum open area for single-line OES anywhere from 30% down to under 1%, so the limit is tool-specific. One conference abstract (Goodlin, AVS 2000) reports a single-line method still working at 0.7%.
- Resist is itself a source of carbon, hydrogen and oxygen. SOP Rev 4 reports that the CO approach failed with SPR 3622 resist. Rev 4 also lists resist etching as fast as oxide (7.37 versus 7.11 nm/min).
- The CN band at 387 nm is not a resist marker on this tool. It saturated on a wafer with no resist when nitrogen was present.
- Two transferable ideas: subtract a reference run (US12046522), and normalise each trace to its own early-run average (US6190927).
- Honest outlook: a chemistry endpoint for resist-on-oxide may not be achievable on this tool. The fringe route might still work in the open areas if resist does not swamp it. Plan a fallback (see `QUARTER_ROADMAP.md`).

### 3.4 Chamber seasoning and drift

- Wall condition changes radical densities and etch rate (Agarwal and Kushner 2008; Klimecky et al.). Both studied chlorine etching of polysilicon, so only the general lesson carries over.
- The one oxide-etch number: Lee et al. 1999 saw the oxide rate drift from 5,300 to 6,000 Å/min as wall polymer built up, about 12%. That is much smaller than a factor of two.
- Schaepkens et al. found wall temperature changes how fast fluorocarbon is lost to the walls. That fits a "first run of the day is different" effect.
- No source covers a turbo replacement.
- This tool has no load lock, so every wafer follows a nitrogen vent. Air and water on the walls after each vent are part of "seasoning" here.

Plain meaning: seasoning is real but the literature size (about 12%) does not explain 7 versus 15 nm/min by itself.

### 3.5 Pressure control

- This tool controls pressure "upstream": the PID changes the flow of the MFCs you select and leaves the rest fixed. GV1 is set by hand. [manual pp. 39, 56]
- So the argon fraction changes whenever the PID moves, and every line-to-argon ratio shifts with no chemistry change.
- Papers about throttle-valve hunting do not apply; this tool has no automatic throttle valve.
- At a fixed pressure and fixed flow, gas residence time is fixed whatever pump is fitted. A new turbo can only matter through chamber dryness after pump-down and through where GV1 ends up. [inferred]
- "Turn the PID off" is refuted as a default: it is the only automatic pressure control.

### 3.6 Endpoint algorithms

Vendor practice agrees across US6190927, US6969619 and the Oxford settings in the USC SOP:

1. Ignore the first part of the run (ignition is not steady).
2. Normalise the signal to its own average over an early window.
3. Smooth it.
4. Trigger on a level or a slope crossing a threshold.
5. Require the condition to persist for several seconds.
6. Always cap the step with a maximum time.

What PLASMICON can do [manual pp. 50 to 53]: a Wait For step takes a Duration, a Tag Value, or an Expression built from `+ - * / ^`, comparisons, AND and OR. No filter, latch, timer or timeout is documented. Only CH1 to CH10 reach the recipe engine. So smoothing has to happen in OES Capture (scan averaging), and persistence has to be built from repeated steps. Details and the sign-off requirement are in `QUARTER_ROADMAP.md`.

One unverified detail: a helper summary of US6969619 gave "maximum process time 20 to 50% of clearing time". That is probably "20 to 50% longer than". Not checked.

### 3.7 Hydrogen addition

H2 can make the etch more selective to silicon (US5310454, snippet only). That would make the change at clear sharper. But selectivity depends on the reactor, and the only H2 run on this tool was slow and nitrogen-contaminated. Not for the first weeks, and not before the professor has looked at the nitrogen question.

## 4. Verified-claims table

| # | Claim | Verdict | Reason | Source (how checked) |
|---|---|---|---|---|
| 1 | CO emission falls when oxide clears in CF4 | CONFIRMED in principle; size on this tool unproven | Three patents agree; wafer oxygen is under 1% of the feed here | US4493745, US5290383 (helper read) |
| 2 | Argon lines mask CO near 482 nm | CONFIRMED for 451 / 519.8 / 561; 483.5 is at noise; 608 untested | Section 3.1 | US5290383; `ARCHIVE/analysis/reports/full_spectrum_peaks.csv`, `ARCHIVE/Wafer_1_data/Mid Backside Run.csv` (read by the analyst; spectrum re-computed) |
| 3 | Use CO lines at 210 to 236 nm | REFUTED for this tool | 30 counts or fewer there in the baseline spectrum | Same patent; archive spectra (re-computed this session) |
| 4 | F 704 / Ar 750 falling to 95% marks oxide clear | PLAUSIBLE, weak | Different chemistry; USC's two calibration points conflict; our F/Ar fell 37% with half the oxide left | USC SOP (read in full) |
| 5 | Ar 750.4 is the right reference; 811.5 is not | CONFIRMED | 811.5 is fed from long-lived argon states | Francis et al. 1998 (search summary); AVS 2019 PS-WeA3 (helper read) |
| 6 | Single-line OES needs about 30% open area | PLAUSIBLE; the number does not transfer | Sources range from 30% to under 1% | US7746473 (helper read); Goodlin AVS 2000 (abstract) |
| 7 | Resist defeats a CO endpoint | CONFIRMED qualitatively | Rev 4 reports the failure; resist and oxide etch at similar rates | SOP Rev 5 text, Rev 4 note and Appendix A (read this session) |
| 8 | CN 387 nm marks resist | REFUTED for this tool | Saturated on a resist-free wafer; the band is also used as an air-leak indicator | Lab 3 spectra (re-computed this session); US7456939 (search summary) |
| 9 | Wall polymer changes oxide etch rate | CONFIRMED at abstract level, about 12% | Different reactor type; direction on this tool unknown | Lee et al. 1999 (search summary) |
| 10a | A new turbo shortens residence time at the same setpoints | REFUTED | Residence time is pressure × volume / flow | Physics; US6716302 (snippet) |
| 10b | The rate rose from 7 to 15 nm/min because of the turbo | UNVERIFIED | The archived 7.65 is a different recipe; the 15 is not in the archive | `ARCHIVE/Lab 3/analysis_generated/LAB3_ANALYSIS_REPORT.md` (read) |
| 11 | Turn the PID off to remove the flow confound | REFUTED as a default | It is the only automatic pressure control | Tool manual pp. 39, 56 (re-read this session) |
| 12 | Arming delay, window normalisation and persistence prevent false triggers | CONFIRMED as vendor practice | Two patent families and Oxford defaults agree; PLASMICON version untested | US6190927, US6969619 (helper read, partial) |
| 13 | H2 addition gives high selectivity and a sharper endpoint | PLAUSIBLE, unproven here | Reactor-dependent; our only H2 run was contaminated | US5310454 (snippet) |
| 14 | Plasma light reflected from the wafer gives thickness fringes that stop at clear | CONFIRMED in principle; PLAUSIBLE on this tool | Manual and Mackenzie paper describe it; one mixed data set | Tool manual p. 42 (re-read this session), Mackenzie 2013 (read by the analyst); US4328068 (search summary) |

Two corrections to things written earlier:

- The OES Capture trend graph holds 3,600 points, so its time span is 3,600 × the interval between points. It is not a fixed 30 minutes. The disk log from Enable Logging is separate and continuous (`LOGGING_QUESTIONS_RESOLVED.md`).
- The spectrometer's lines are about 2.5 nm wide in the archived spectra [measured]. An earlier note assumed 1.2 nm. Lines closer than about 3 nm overlap.

## 5. What this means for the channel list

Provisional set for the first sessions. The positions are what this spectrometer reports, taken from the archived spectra. The expected counts are the Sept 14 values scaled to 500 ms; treat them as rough, since that run's recipe was never verified.

| CH | Type this (nm) | Likely line (assigned by position, not confirmed) | Role | Expected counts at 500 ms |
|---|---|---|---|---|
| CH1 | 750.3 | Ar 750.4 (+751.5) | Main argon reference; red fringe channel | about 3,800 |
| CH2 | 706.6 | Ar 706.7 | Same-colour partner for the fluorine lines | about 500 |
| CH3 | 703.4 | F 703.7 | Fluorine | about 200 to 300 (weak) |
| CH4 | 685.6 | F 685.6 | Fluorine cross-check | about 350 |
| CH5 | 297.5 | CO 297.7 (candidate) | Oxide product, clear of argon; shortest fringe period | about 450 |
| CH6 | 420.0 | Ar 419.8 / 420.1 | Blue argon line; blue fringe channel | about 3,600 |
| CH7 | 439.6 | SiF or Ar+ (undecided) | Possible silicon-exposure marker | about 300 |
| CH8 | 336.9 | N2 337.1 | Air / vent-gas index | about 500 |
| CH9 | 656.3 | H-alpha 656.3 | Water index now; resist index later | under 400 |
| CH10 | 387.4 | CN 388.3 | Nitrogen-plus-carbon index | about 300 |

One change from the earlier analysis: CH6 is 420.0 nm, not 430.0 nm. In the baseline spectrum the 420 nm line is three times stronger (754 versus 233 counts at 100 ms) and stands clear, while 430.0 nm sits on a crowded shoulder [measured]. The cost: 420 nm overlaps a nitrogen band, so if CH8 shows a lot of nitrogen, distrust CH6 and use the 430 nm line from the full-spectrum snapshots instead. Second caution [from memory, not checked]: the 420 nm argon blend may be fed from long-lived argon states in the same way as 811.5 nm. So CH6 is a fringe and brightness channel only. CH1 (750.3) stays the reference.

The positions and counts in this table are measured. The line names are assignments by position and by standard line lists recalled from memory; none has been confirmed on this tool.

Ratios to compute afterwards, offline:

- **Fringe detectors:** CH6 / CH1 (blue over red) and CH5 / CH1.
- **Chemistry, fringe-cancelling:** CH3 / CH2 and CH4 / CH2.
- **Chamber state:** CH8 / CH1 and CH9 / CH1, read one minute after ignition.
- Never use 811.5 nm as the reference.

Visible CO candidates (483.5, 519.8, 608 nm) stay out of the channel list. Check them in full-spectrum snapshots of one oxide run and one bare-silicon run. OES Capture has no documented continuous full-spectrum logging and staff do not know of one, so plan on timed manual snapshots (one a minute after plasma-on, then every 2 to 5 minutes, one just before plasma-off); see `LOGGING_QUESTIONS_RESOLVED.md`, Question A. Those two runs decide the final set; then keep it fixed for the quarter.

## 6. What the literature cannot tell us

These need measurements on this tool:

1. Whether fringes appear at the baseline recipe and stop at clear.
2. Whether any chemistry line changes by more than the run-to-run drift at clear.
3. The baseline etch rate and how repeatable it is.
4. How much the first run after a vent differs from a second run.
5. What resist does to all of the above.
6. Whether PLASMICON's expression step is reliable enough to stop a recipe.
