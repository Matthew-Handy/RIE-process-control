> **15 Dec 2026 correction.** For Session 3 use the [revised plan](../../lab_sessions/SESSION_3_PLAN.md) and [independent audit](../2026-12-15_audit/AUDIT.md). The original notes below are preserved. The RF graph has positive endpoints only. Treat 120 s as nominal. The rate is provisional and agreement in timing cannot prove clear. Under the hypothetical 20 L assumption the pressure rise corresponds to about 0.20 sccm at equal reference temperature, not 0.003. Section 7 is superseded.

# Session 2 (2026-12-09) analysis: recipe B1, wafer W2 (168 nm oxide, 2:00 etch)

Data: `Session 2/` in the repo root (OES disk log, 4 PLASMICON graph exports) plus the F20 values in `data/2026-12-09_W2_before_after_map.csv`. Script: `make_S2_analysis.py`; figure `S2_run_overview_2026-12-09.png`. All times PC clock. No DATALOG exists (see 6).

## 1. Result in one paragraph
B1 etched W2 by **91.3 nm (plan-point mean; all nine 90.4) in exactly 120 s = 45.6 nm/min**. The plasma was stable and well controlled: pressure 7.27 mTorr (SD 0.33), flows flat at 5.6 / 25.1 sccm, no PID drift, no bias-only pre-phase. The film was **not** cleared (about 77 nm left), so **this run contains no endpoint**; it supplies the rate, a clean pre-clear OES baseline, and a testable prediction.

## 2. What the logs establish (data)
| Item | Value | Source |
|---|---|---|
| Plasma on / off | ICP and bias both from **11:41:47** to **11:43:47** (240 samples at 2/s) | RF export; OES signal starts +0.5 s, ends +122 s; pressure falls 11:43:47 |
| Bias-only phase | **None** visible (RF1 and RF2 start the same second) | RF export |
| Pressure at plasma | mean **7.27 mTorr**, SD 0.33, range 6.3-8.0 | Process Pressure export |
| Pressure before ignition | rose from the 0.5 floor to ~5.9 at 11:39:30 (gas in, GV1 open); GV1 throttled about 11:40:30-11:40:50 to 7.3-8.4 (peak 9.3); 6.9 at ignition | same |
| Flows | MFC01 5.6 sccm, MFC04 25.1 sccm, steady 11:39:40-11:43:40; MFC02/03 zero | Gas export |
| RF "forward" | exactly 100.0 W and 20.0 W for every sample: it is the setpoint, **not a measurement** (photos showed ~95 / 15-16 W) | RF export |
| Hold step 8 | flows reached setpoint about 11:39:45, ICP on 11:41:47 = 2:00 hold | gas + RF |

The user's screen reading (7-7.3) was right. My earlier 3.5-4 mTorr reading of the graph photo was wrong (log-axis misread). This resolves the open pressure question: **7.3 mTorr, not 10**. B1's setpoint intent (8) was approached from below and held within about 1 mTorr.

## 3. Rate
- 45.6 nm/min from 91.3 nm in 120.0 s (plasma time now known from the RF log, so the 115-125 s uncertainty is gone). Remaining uncertainty is F20: uniformity SD 4.1 nm, and the poor post-etch fits (see 5).
- Local removal 84.9-96.4 nm (top plan 96.4 fastest, bottom edge 84.9 slowest). Pattern is not radial (top edge 91.4 is near the mean), so it is not a simple edge-fast/centre-fast bowl; one run, one map, do not over-read.
- Against history: 3x the "~15 nm/min new turbo" figure and 6.5x last quarter's 7 nm/min. Those were other recipes (pressure, power, bias unknown), so this is a recipe effect, not proof of the turbo.
- **Session 1 cross-check:** 148.6 nm at 45.6 nm/min clears at **196 s** after ICP on; the S1 plasma event was at 188-226 s (F703/F685 down ~13-20 %, CH 387 up 60 %+; S1 bins show the step at about +185-200 s). Agreement is good and favours "the S1 event was the clear". It is **consistent, not proven**: a single rate, a single event, and S1 had a 166 s bias-only phase that may have removed a few nm first.

## 4. OES in the first 120 s (no endpoint, but a clear baseline)
- All 12 channels are live today. **On 12-02 H-beta and CO-related2 were set to 179.8 nm** (dead, ~25 counts), so S1 had only 10 live channels. Today's two are real signals (CO 451.0 is the 2nd-largest after Ar/Siox 420).
- No abrupt step at any time (largest 6 s-bin step 6.8 % at +36 s on H-alpha/H-beta/Ar 706.9 together, a common-mode wobble). The S1-style signature (F down, CH 387 up, abrupt) is **absent in 0-120 s**, as expected for an uncleared film.
- Smooth drifts, strongest after +60 s (vs Ar 750.6, which is flat to +0.6 %/min):
  - Down: SiF 439.4 -23 %/min, CO 451.0 -24 %/min, Ar/Siox 420 -26 %/min, CH 387.2 -17 %/min (CH peaks about +60 s then falls).
  - Up: F 685.3 +6 %/min, F 703.4 +4 %/min; F703/Ar706.9 0.60 to 0.70 over the run.
  - Early transient (first 30 s): H-alpha/H-beta fall to 27-34 % of the +2 s value, CO/SiF/420 to 20-50 %: water/hydrocarbon desorption and surface conditioning, not etching.
- Meaning (inference): "products down, F up" is the loading-effect direction, i.e. consistent with a **slowly falling consumption of F as oxide thins or the chamber conditions**. It cannot be separated from seasoning or wafer heating with one run. It also means a *rate that slows with time* is possible (if the rate follows the product emission, 45.6 is an average). S1 argues against a large slowdown (148.6 nm gone in 190 s needs a near-constant 47 nm/min), but that argument assumes the S1 event is the clear.
- 337 nm (nitrogen-like, "OH-related") is **half of S1** (8.4k vs 18.7k counts at +10-30 s) and flat. Consistent with a lower air/N2 contribution today. 387.2 CH is 0.7x S1.
- Other S1 vs S2 differences: Ar 750.6 1.7x higher at +10-30 s but only 1.2x by +100-120 s (pressure 7.3 vs mean 8.3; no bias-only pre-phase; slower fall). Treat absolute counts as not comparable run to run.

## 5. Caveats and open items
- **F20 fit quality:** point 9 gof 0.795; others unreported. A fluorocarbon residue, roughness or poor optical model can bias thickness by several nm. Get the gof of the plan points (1, 2, 5, 6, 8) before quoting 45.6 to better than +/-3 nm/min.
- **Process pressure and power:** 7.3 mTorr and 100/20 W setpoints; delivered power and DC bias are unknown. Photograph the Biasing screen next time.
- **Mapping assumption** (position order) is inferred from the user's description; flat-bottom assumed.
- **One wafer, one run, one day.** Chamber seasoning differs between sessions and was not controlled.
- **Pump-down:** slower than S1 by roughly 10 min to 1e-4 (about 72 min from the ~10:17 start vs 61 min); start time approximate.
- **Leak-up:** closing GV1 at 11:30:24 from a base of 1.01e-4 Torr gave a **linear rise of 1.29e-4 Torr/s (7.7 mTorr/min)**, 1 mTorr after about 8 s (not "seconds to 4.5e-3": 4.5e-3 at +39 s), 8.0e-3 at 11:31:30; reopened about 11:31:33 and back to 1.0e-4 by 11:33:35. At an assumed 20 L that is ~2.6e-3 Torr L/s (about 0.003 sccm), 1e-4 of the 30 sccm process flow, negligible for this process. A linear rise cannot separate a leak from steady outgassing. The planned 5-min leak-up with a 1e-3 abort is not usable as written: it aborts within ~10 s.
- **Base pressure was still falling** (1.0e-4 at 11:29:38, 9.3e-5 at 11:35): gas was added before the chamber had fully pumped down; fine for this etch, but a seasoning/water variable.

## 6. Logging failure (affects the plan)
PLASMICON DATALOG was not recording: the green button is a **toggle** ("Start/Stop recording to log file"), no `DATALOG_2026-12-09.csv` exists and the 12-02 file was not modified. CLAUDE.md said it auto-runs; that was wrong and is corrected. The data were recovered from the graph exports (right-click export to clipboard works), which hold only a 1-hour window and 1 s samples. Missing forever: nothing material to this analysis except RF reflected/DC bias, which were never in the log anyway. OES Trend View export was not taken (OES disk log at 1.5 s covers it).

## 7. Prediction for the next run (re-run W2, ~77 nm left)
Same B1 conditions: clear **about 101 s** after ICP on (91 s for the top-plan and top-edge points, 119 s for the bottom edge). Expect the clear to be smeared over **~90-120 s**, and the OES change to be gradual over that span, not a step (nine spots clear at different times).
- If the S1-type event (F down, CH 387.2 up) appears at about 90-120 s: it is the clear. Rate and OES agree. Endpoint recipe is workable.
- If it appears at 188-226 s regardless: it is a chamber/time effect, not the clear (and then none of the OES changes is validated).
- If there is no event by 240 s: slow rate or wrong channel; measure the wafer and reassess.
- Run 3:30-4:00 so the 188-226 s window is also covered (needs a duration edit, Save As; professor OK for the longer run is cheap to get). Take the F20 nine-point map after, using the same order, to see what clearing looks like (bare Si reads ~0 or fails the fit).
- Expect the rate to be slightly different if seasoning changes; log the time of any change relative to ICP on.
