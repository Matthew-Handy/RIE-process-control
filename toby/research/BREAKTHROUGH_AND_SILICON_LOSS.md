# What changes at breakthrough, and how much silicon do we lose?

**Research decisions • 15 Dec 2026 • S3–10**  
[Lab plan](../lab_sessions/SESSION_3_PLAN.md) · [Eight-session roadmap](ENDPOINT_ROADMAP_S03_S10.md) · [Student protocol](../handoff/SESSION_3_CONTROL_ASSIGNMENT.md)

Keep S3 on the original unmasked W2. Preserve the B1 process, the 120 s gas-only hold, 270 s timed overetch and all 12 existing OES windows. The new work fits around the scheduled runs. It adds an optical comparison for the lead and a test of the silicon-loss estimate for the student. No gas, RF, cleaning or wet-process changes are authorized by this note.

## 1. Test whether the reference hides the endpoint

From the original S2 OES disk file, the following are medians of raw counts and of **sample-by-sample ratios**, aligned to the first RF1 graph marker at 11:41:47. Each half-open interval contains 20 samples. These data are from a nominally partial etch with substantial residual film. S1 row 9 was 179.8 nm and cannot supply a 451 nm comparison.

| Seconds | 451.0 | 420.0 | 750.6 | 451/420 | 451/750.6 |
|---|---:|---:|---:|---:|---:|
| 30–60 | 13,959 | 34,963 | 24,181 | 0.39845 | 0.57579 |
| 60–90 | 11,473 | 29,289 | 21,744 | 0.39212 | 0.52681 |
| 90–120 | 10,177 | 25,682 | 21,851 | 0.39582 | 0.46596 |
| First to last | −27.10% | −26.55% | −9.64% | −0.66% | −19.07% |

The paired decline is interesting precisely because it cancels. If the two bands also change together at breakthrough, the ratio could hide the event. Neither the chemical identity of the light nor the time of local clearance follows from the ratio.

**Before looking at S3 results**, keep the original A/B/C definitions frozen. Add the following descriptive comparison, with no stop threshold, to both W2 and the independent Si control.

1. Verify stored row 9 = 451.0, row 12 = 420.0 and row 1 = 750.6 nm, seven-pixel average and matching acquisition settings. Keep raw spectra if already feasible without interrupting acquisition. Check pixel saturation, especially during startup. An averaged value below the ceiling does not certify all pixels.
2. Plot the three raw channels and both ratios against the same RF1 time origin. Inspect the full trace. Use fixed 30 s windows through 180 s, the 188–226 s alternative and the following 226–256 s interval. Report missed coverage. Preserve any unbinned changes between windows.
3. Compare pre-event drift and scatter with any sustained change. Report sign, onset, duration and amplitude alongside A/B/C and the independent film verdict. If 451 and 420 move together while their ratio stays flat, report cancellation. If the denominator alone causes a feature, reject a chemical interpretation. A similar feature on the matched Si control argues against oxide specificity.
4. Keep the comparison exploratory until it repeats on a separate oxide day with adequate controls. Any new trigger requires a separately frozen prospective test. Do not use S3 to both choose and validate a cutoff.

From [the audit folder](../analysis/2026-12-15_audit), run `python challenge.py` for historical data or `python challenge.py FILE.csv "YYYY-MM-DD HH:MM:SS.s" DURATION_SECONDS` for a new run. Use the independently verified RF1 time and pre-shutdown duration. [The calculation](../analysis/2026-12-15_audit/optical_check.py) omits windows beyond that duration. Missing, flat, clipped or invalid inputs can leave the comparison unscorable. [Reproduction output](../analysis/2026-12-15_audit/challenge_results.txt).

**Thin-film ambiguity.** The standard [KLA F20 specification, p. 2](https://www.kla.com/wp-content/uploads/Filmetrics_Datasheet_-_F20_Q8n.pdf#page=2) starts at 15 nm and variants differ. Verify the installed head and model. A displayed 1–5 nm alone cannot distinguish oxide, native regrowth, residue or fit error. On a blanket bulk Si wafer the optical film reading also lacks a fixed reference for how much substrate has receded. Use paired metrology for that question.

**Other bands.** CO emission near 483 nm has commercial precedent in [Oxford Instruments' manual, p. 178](https://www3.nd.edu/~dheemstr/equipment/etch_oxford/operation_manual.pdf#page=178). The [local spectral review, sections on rows 8 and 9](OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) discusses 451, 483.5 and 519.8 nm and the lack of a resolved SiF peak near 439.4 nm in archived spectra. Review 483.5 and 519.8 against actual spectral resolution and neighboring lines only if the present channels fail. Capture a spectrum first. No guaranteed direction for SiF and no assumption that all oxygen comes from the target film.

## 2. Reference design for S4–7

The lead arranges a reproducible, lab-compatible lithographic design and stock before using any protected references. Prioritize a known step and a no-plasma preparation control. Freeze the geometry before the matched Si control if possible. An unmatched S4 control has limited transfer to masked oxide. Keep the same mask, exposed fraction, materials, plateaus, profile direction and orientation on comparable days. No freehand droplets on W2.

For n circular protected regions of diameter d on a 100 mm wafer, the nominal protected percentage is 100 × n × (d/100)², ignoring the flat, fiducials and edge exclusion. Three 1 mm diameter regions cover 0.030%, nine cover 0.090%, and nine 2 mm regions cover 0.360%. These are design examples. A small area does not prove negligible loading, outgassing, local edge effects or optical interference.

Start with a drawing registered to the nine map sites. Verify pad size against the actual optical spot, scan range, alignment error and required flat plateaus. If only three sites are feasible, preserve center and opposite radial sites with the same layout across days. Save registration images, mask survival, raw profiles and edge exclusions. Do not infer the worst point on the entire wafer from the worst measured point.

## 3. Two estimates from one step

**Primary estimate A** uses the existing [witness definition](../handoff/SESSION_3_CONTROL_ASSIGNMENT.md). After mask removal and before any intentional oxide removal, finish and archive the residual-oxide assessment, reference measurements and registered profiles. Always use signed height = protected reference minus open site. All lengths are nm.

- A = H1 − H0 − T0 + R + P − blank. This corrects the measured height change for the local starting film, residual film, reference loss and a separately measured remaining preparation bias. Account for each correction only once.
- Example for intuition only. If an ideal 173 nm step and a 168 nm film each have ±2 nm absolute bounds, the 5 nm difference has a conservative ±4 nm bound. The smaller 2.8 nm combined standard uncertainty would require independent standard uncertainties. The calculator uses absolute bounds.

**Optional cross-check B** applies only to sacrificial patterned references, after all A data are preserved. If a trained wet-bench user has an established approved oxide-removal process and the metrologist can bound its effects, remeasure the same registered site after independent confirmation that the two surfaces are comparable. Keep a matched no-plasma companion, signed initial Si interface offset and full-process blank. Otherwise leave B pending. There is no added chemical task for the incoming student.

- B = H2 − Si0 − blank2. H2 is the signed final Si-to-Si step. Si0 is the pre-existing protected-minus-open silicon interface height difference, not necessarily zero. A possible estimate is H0 − (initial reference oxide − initial opening oxide) for a verified simple stack at the same coordinates. Bound all contributing errors. If Si0 is not measurable or defensibly bounded, B is unresolved.
- blank2 is the remaining signed differential processing bias on the matched blank after its own initial offset correction. Differences in surface history, oxidation, residue, roughness and registration can survive common corrections. Check whether the blank represents exposed and protected surfaces. A failed mask invalidates the comparison.
- B reduces dependence on subtracting the full oxide step, but cannot reconstruct missing pre-strip evidence. [Buffered HF surface research](https://www.sciencedirect.com/science/article/pii/S003960280300952X) shows a possible role of dissolved oxygen. Neither a wet strip nor a plasma cleanup is assumed neutral. Any HF-containing process requires the facility's dedicated procedures and authorization. See [Princeton EHS guidance](https://ehs.princeton.edu/laboratory-research/chemical-safety/chemical-specific-protocols/hydrofluoric-acid).
- Choose profilometry or AFM by measured uncertainty on a known step, scan range, local roughness and ability to cross a registered boundary. A small AFM scan of the middle of one plateau cannot establish a step. Report roughness separately. No universal depth cutoff is assumed.

**One data sheet for both methods.** Duplicate [paired_steps.csv](../analysis/2026-12-15_audit/paired_steps.csv) for each study. Modify the site list to cover every required location. Use `witness.py` with that file for A and the actual process limits. For B add H2, Si0 and blank2 with their nonnegative absolute bounds u_H2, u_Si0 and u_blank2. Verify profile and blank IDs, geometry and registration before marking quality and pair_quality as `verified`. Run `python paired_steps.py YOUR_COPY.csv` in the audit directory.

[The comparison](../analysis/2026-12-15_audit/paired_steps.py) reports B − A and conservative bounds. OVERLAP means compatible intervals. DISAGREE or CHECK MODEL means investigate coordinate shifts, initial interface, reference failure, remaining layers and blank corrections. UNRESOLVED means missing qualification. Never select the smaller result by convenience or count a paired measurement as two independent wafers. If B is unavailable, keep a valid A with explicit limitations. Conflict blocks a silicon-loss claim until resolved.

## 4. Does loss grow linearly after breakthrough?

At site i the actual loss is the integral of the local silicon removal rate from its own breakthrough to physical end. Both the time of local exposure and the rate may vary. A steady bare-Si rate multiplied by time after a global OES call is a comparison model. Neither a fixed 5–15 s transient nor a constant rate is established. [IBM's silicon-loading experiments](https://research.ibm.com/publications/the-effect-of-cathode-materials-on-reactive-ion-etching-of-silicon-and-silicon-dioxide-in-a-cflessinfgreater4lessinfgreater-plasma) support testing exposed area as a factor.

| Session | Independent measurement | What it can decide |
|---|---|---|
| S3 | W2 pre/post residual map and repeat positions. Preserve unmasked condition. | Optical timing and film evidence only. W2 lacks a protected height reference. |
| S4 | Si negative. If a matched protected step is already feasible, record actual duration and apparent recess. | Comparison with Si exposed from the start. A single control gives an average under that loading, not an instantaneous breakthrough rate. |
| S5 | Same registered mask on oxide. Freeze the rule and predicted timed end first. Collect A, then optional B on a sacrificial sample. | First loss bound, location and preparation check. |
| S6 | Second matched oxide end time, selected to bracket the useful interval within the study's allowance. | Test whether the later end has resolvably more loss. Treat measurable residual as an interval constraint. |
| S7 | Repeat the most informative permissible condition. Prioritize qualifying through-clears for automation. | Test repeatability of the limiting site and whether a simple loss estimate remains plausible. |

Plot signed recess and residual bounds by site versus observed end time minus confirmed optical call. Preserve measured output timing and uncertainty separately. Mark absent calls as censored. Compare matched sites at two times only when film state, geometry and timing are comparable. For later minus earlier loss bounds [L2,U2] and [L1,U1], use [L2−U1,U2−L1]. A positive lower bound supports increased loss. If the time difference is unresolved, do not report a slope. Two different wafer days cannot by themselves isolate curvature, local breakthrough time or a rate transient. Use an independent thickness bracket or calibrated in-situ measurement to separate them. A useful deliverable even with limited data is the worst supported recess at each tested delay.

**Selectivity and future recipes.** Record oxide and Si rates separately under matching conditions, loading, geometry and measurement intervals. Use an interrupted, measurable oxide loss and a matched Si reference with known exposure. A ratio across unlike runs is a scenario, not an intrinsic recipe value. If loss is below resolution, report a lower bound on selectivity using a positive upper bound on Si rate. Never claim infinity or zero electrical damage.

For scale only, 45.6 nm/min oxide for 30 s corresponds to 22.8 nm oxide-equivalent exposure. Hypothetical constant oxide/Si selectivities of 1, 2, 5, 10, 20 and 50 imply 22.8, 11.4, 4.56, 2.28, 1.14 and 0.456 nm Si. These are not measured B1 losses. [Published plasma results](https://research.ibm.com/publications/fluorocarbon-high-density-plasmas-ii-silicon-dioxide-and-silicon-etching-using-cflessinfgreater4lessinfgreater-and-chf) depend on the particular reactor and chemistry.

If measured loss closes the operating window, consider a separately qualified selective finishing stage. Improved passivation may weaken the fluorine-consumption signal or suppress oxide removal. Retest the optical signature, false calls, residue, chamber history, physical window and electrical effects from scratch. A finite Si film over a buried oxide is another future calibration option only after verifying optical sensitivity and transfer to bulk silicon. No recipe, gas, bias, pressure or cleaning changes follow automatically from this hypothesis.
