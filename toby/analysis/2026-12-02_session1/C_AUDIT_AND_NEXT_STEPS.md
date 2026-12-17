# Session 1 (2026-12-02): independent audit of analyses A and B, and what to do next (agent C)

Job: try to break the load-bearing claims in `A_TIMELINE_PROCESS_QA.md` and `B_ENDPOINT_SIGNAL_ANALYSIS.md`. Everything numerical below was recomputed from the three raw files only (`Session 1 12-2-26/`, read-only, SHA-256 prefixes d1e64d2200ff, 9ae787e83098, 511decff434f, unchanged). A's and B's tables were not used as inputs. Scripts: `scripts_C/`. Tables: `tables_C/`. Figures: `figures_C/`.

Time zero is the first OES sample that shows ICP light, 11:32:01.5 PC clock (B's convention; A's is 0.2 s later).

Verdict words: **CONFIRMED** = I recomputed it and it holds. **PLAUSIBLE** = consistent with the data, not shown. **UNSUPPORTED** = the data do not carry the claim as worded. **REFUTED** = the data or a primary source contradict it.

Tags: [measured] from the raw files; [inferred] a deduction that could be wrong; [recall] from memory, not looked up; [lit] from a source listed in `research/LIT_REVIEW_UPDATE_2026-12-02.md`.

---

## 1. Verdict table

| # | Claim (source) | Verdict | Evidence in one line |
|---|---|---|---|
| 1 | Bias on 11:29:15.7, ICP on 11:32:01.7, RF off 11:45:50.9; ICP 830 s; bias-only 166 s (A, B) | **CONFIRMED** | Enable flags and OES light agree: 829.2 s by flags, 830.0 s by light, 166.0 s bias-only. |
| 2 | OES covers 100 % of the plasma; the three files are one data stream (A, B) | **CONFIRMED** | All 856 CSV rows and all 1,284 fresh DATALOG rows equal a Trend sample to rounding. This is one measurement stored three times. Agreement between the files is not replication. |
| 3 | A multi-channel change happens 188 to 226 s after ICP on (B) | **CONFIRMED** | My own ramp fits: starts 188 to 200 s, ends 206 to 232 s (medians 189 and 223 s) in 14 strongly changing series. Present in raw counts, with opposite signs in different channels. |
| 4 | The event is not an instrument artifact (B, implied) | **CONFIRMED within the limits of the files** | No common offset (changes run from -640 to +5,830 counts); unused rows unchanged (29.9 to 28.8 counts); cadence, 1/7-count quantisation and noise-to-signal identical before and after. Not excluded: a small wavelength shift of the spectrometer (no spectrum saved). |
| 5 | The event does not coincide with a logged process change (A, B) | **CONFIRMED for pressure, flows, RF power; qualified for matching** | Pressure step +0.12 mTorr (noise 0.04); flows within 0.08 sccm of a smooth ramp; RF 100/20 W, reflected below 1 W. But the matching network was active from 141 to 252 s (section 3.3). |
| 6 | F/Ar ratios fall about 21 %; 387.2 nm rises 66 % (B) | **CONFIRMED as numbers**; line names **UNSUPPORTED** | 703.4/706.9 -19.8 %, 685.3/750.6 -19.4 %, 387.2 nm +61 % (fit) or +67 % (30 s means). No spectrum was saved, and the plasma was nitrogen-rich, so "F" and "CN" are window labels, not identified species. |
| 7 | Five blue/UV channels pass an interference minimum in wavelength order; the line reaches zero oxide near 196 s (B) | **Reproduced. As proof of interference: PLAUSIBLE, not more** | My minima: 105.5, 107, 118.5, 131.5, 142 s. Line: 46.6 nm/min, zero at 200 s, 155 nm at ICP on. Robust to 1,080 analysis variants (84 % pass). But with five channels the wavelength order cannot be separated from emitter type, the two "independent checks" are one, and the chance level is 2 to 15 % (section 3.4). |
| 8 | The event is the oxide clearing (B: "best-supported, not validated") | **PLAUSIBLE** (leading hypothesis) | Nothing I tried breaks it. Nothing in one run proves it. No independent thickness-versus-time point exists. |
| 9 | Etch rate 39 to 47 nm/min (B) | **UNSUPPORTED as worded** | It needs claim 8 and also needs the 166 s bias-only phase to have etched nothing. If the bias-only phase etched like the ICP phase, the same event gives 23 to 25 nm/min. Supported statement: 23 to 47 nm/min if claim 8 is true. |
| 10 | About 10 minutes of silicon over-etch (B) | **PLAUSIBLE**, conditional on claim 8 | Untested. It predicts roughly 90 to 460 nm of silicon removed (selectivity 5:1 to 1:1). No step exists on the wafer to measure. |
| 11 | No endpoint-like feature where 12.7 to 20.9 nm/min would clear (B) | **CONFIRMED**, and extended to slow features | No sharp step. No slow step either: between 6.7 and 12.3 min the largest slow fall in an F/Ar ratio is 0.7 to 1.0 % (110 s wide) against family-wise limits of 1.6 to 2.0 %. |
| 12 | F20 "0.0 nm" after the etch means the wafer is clear | **UNSUPPORTED** | Three unknown spots, 2-hour-old baseline, instrument floor about 15 nm [lit]. It supports "under about 15 nm at three spots". |
| 13 | Pressure never reached the 10 mTorr setpoint; mean 8.3 mTorr (A) | **CONFIRMED as a gauge reading**; as true pressure **PLAUSIBLE** | The gauge works at 0.1 % of its full scale and its read-out carries electrical offsets. With the offset episodes put back the mean is about 8.4 mTorr. |
| 14 | PID ramped CF4 25.1 to 30.5 and "Ar" 5.5 to 6.7 sccm (A) | **CONFIRMED** | Same numbers. Smooth; no step at the event. |
| 15 | The pressure reading sagged between +6.5 and +10 min (A) | **CONFIRMED as a reading**; a real pressure change is **UNSUPPORTED** | No OES channel follows it: at the fitted sensitivities a 20 % sag goes with only 1.4 % in Ar 750.6 and 1.4 to 2.8 % in the F/Ar ratios. Most likely the gauge or its read-out [inferred]. |
| 16 | ICP match steps at +147 and +178 s (A) | **CONFIRMED**, with a new finding | Every logged match move and RF switch falls inside a "read-out offset" episode. 7 of the 16 episodes of the ICP step fall between 141 and 252 s. |
| 17 | Ratios to argon do not remove the slow drift (B) | **CONFIRMED** | After the event Ar 750.6 rises 20 % while 703.4/706.9 falls 19 % and 685.3/750.6 falls 34 %. |
| 18 | Physics allows about 40 nm/min at 100 W ICP and 20 W bias (B: "ordinary for an ICP tool") | **PLAUSIBLE** | 20 W on a 100 mm holder is 0.25 W/cm2, a normal RIE power density. Needed ion flux times yield: 0.23 to 0.28 mA/cm2. The literature has no data at these settings. 7 to 21 nm/min is equally allowed. |
| 19 | "F falls because silicon is exposed" (B) | **PLAUSIBLE** | The sign agrees with the loading-effect literature. The size (about 20 %) agrees with rough arithmetic only if the rate was high. The windows are not confirmed to be fluorine. |
| 20 | "Fluorine rises slightly at oxide clear" (old literature review, section 3.1) | **REFUTED as a sourced statement** | No source says this. Sources give "falls" (silicon loads the plasma) or "little change" (selective chemistries). See the literature update. |
| 21 | A 150 mm wafer (the audit brief) | **REFUTED** | The manual gives a 100 mm (4 inch) substrate holder. All arithmetic here uses 100 mm. |

**The five biggest claims in one line each**

1. The event at 188 to 226 s is real and is a change in the plasma: CONFIRMED.
2. The event is the oxide clear: PLAUSIBLE. It is the leading explanation and it is unproven.
3. Interference minima: reproduced and robust as a pattern; as evidence of thin-film optics, PLAUSIBLE only (one coincidence with a 2 to 15 % chance level; emitter type cannot be ruled out with five channels).
4. Rate 39 to 47 nm/min: UNSUPPORTED as worded. Say "23 to 47 nm/min if the event is the clear; at least about 10 nm/min otherwise".
5. Nothing happens at the times the old rates predict: CONFIRMED. "The wafer read 0.0 nm, so it cleared": UNSUPPORTED beyond "under about 15 nm at three spots".

**My reading of the event** [judgment, not a measurement]: the wafer's oxide clearing is the most likely single cause, roughly 6 chances in 10. A chamber, gas-line or wall transient that has nothing to do with the wafer is roughly 1 in 4. The rest is "wafer-related but not a full clear" or an instrument effect. These odds are a way to say "leading but unproven"; do not quote them as results.

---

## 2. What I tried, and what broke

| Attack | Result |
|---|---|
| Recompute the plasma times from flags and from light | Same times as A and B. |
| Is the event only in ratios? | No. It is in the raw channels: 387.2 nm +5,830 counts, 703.4 nm -640, 685.3 nm -567, 336.9 nm +1,400. |
| Is it a background, scan-count or boxcar change? | No. An additive background change would move all rows by similar counts and would move the unused rows. A scan-count change would change the cadence or the noise. Neither happened. |
| Did pressure, flow, RF or PID step at 188 s? | No, within stated limits (section 3.3). |
| Is the minima result an artifact of B's selection rule (at least ten choices made after looking)? | No. 84 % of 1,080 variants of the rule give the same answer. **This attack failed.** |
| Are the blue/UV minima just mixtures of an argon-like and a nitrogen-like time course? | No for 420.0, 439.4 and 387.2 nm (the mixture misses by 5 to 10 times the noise and puts the minima 11 to 16 s late). Yes for 297.7 nm. **Mostly failed.** |
| Is the wavelength order just emitter type in disguise? | **Cannot be tested with five channels.** Shuffles restricted to emitter groups have no power (the true order is the best one in each; p sits at the floor, 0.042 or 0.25). Neither confirmed nor broken. |
| Are "extrapolates to the F20 thickness" and "extrapolates to the event time" two checks? | No. They are one (section 3.4). **Succeeded.** |
| Is 39 to 47 nm/min the only rate the event allows? | No. 23 to 47 nm/min, depending on the bias-only phase. **Succeeded.** |
| Could a slow, smeared late clear hide in the drift? | Only if its F/Ar signature is under about 2 %. Rough loading arithmetic expects 3.5 to 7 %. **Mostly failed**, with stated assumptions. |
| Was the operator doing something at 11:35? | The PC clock in photo 29 reads 11:34: Scope View was opened 10 to 70 s before the event. Opening it did not disturb the log. Anything else needs the student (questions). |

---

## 3. Evidence

### 3.1 Times and files (script `C_01`, table `C_basics.json`)

- Bias enable flag first TRUE 11:29:15.7; bias forward power 11:29:16.7; first light 11:29:17.0 (750.6 nm jumps 29 to 1,016 counts). [measured]
- ICP enable and forward power 11:32:01.7; first bright OES sample 11:32:01.5 (292 to 7,445 to 16,282 counts). The 0.2 s difference is clock labelling.
- Last bright sample 11:45:51.0; first DATALOG row with RF off 11:45:50.9.
- ICP time 830.0 s by light, 829.2 s by flags. Bias-only 166.0 s.
- The Trend export has 2,567 points at exactly 0.5 s. The CSV is every third Trend point (856 of 856 rows match within 0.005 counts). All 1,284 fresh DATALOG rows match a Trend sample to the DATALOG's six significant digits.
- Every value is a multiple of 1/7 count, before and after the event.

### 3.2 The event itself (scripts `C_01`, `C_02`; tables `C_event_raw_channels.csv`, `C_event_ramp_fits.csv`; figure `C1`)

Each series was fitted from 120 to 300 s with a line, a ramp, and a slope change after the ramp. [measured]

| Series (nm) | Ramp start (s) | Ramp end (s) | Step | Step / residual scatter |
|---|---|---|---|---|
| 703.4 | 188 | 222 | -25.4 % | 23 |
| 685.3 | 188 | 224 | -22.3 % | 22 |
| 387.2 | 192 | 228 | +60.9 % | 63 |
| 336.9 | 190 | 206 | +9.3 % | 13 |
| 439.4 | 192 | 202 | +10.1 % | 8 |
| 656.5 | 200 | 230 | -13.2 % | 14 |
| 420.0 | 196 | 232 | -10.9 % | 22 |
| 706.9 | 198 | 230 | -5.9 % | 7 |
| 750.6 | 212 | 226 | -2.3 % | 6 |
| 297.7 | 170 | 196 | +4.5 % | 3 |
| 703.4 / 706.9 | 188 | 216 | -19.8 % | 18 |
| 685.3 / 750.6 | 188 | 220 | -19.4 % | 19 |
| 387.2 / 336.9 | 198 | 232 | +54.4 % | 47 |
| 706.9 / 750.6 (control) | 186 | 224 | -3.8 % | 5 |

- My step sizes for the argon channels (420.0: -10.9 %, 706.9: -5.9 %) are larger than B's "5 % or less". The reason is the model: I let the slope change after the ramp, so part of what B calls a slope change I count as a step. Plain 30 s means before and after give -0.5 %, +0.3 % and +4.2 % for 420.0, 706.9 and 750.6 nm. Either way the argon channels move far less than the "F" and 387 nm windows. What is solid: **argon stopped rising at the event** (750.6 nm: +6.1 %/min before, +1.5 %/min after; 420.0 nm: +10 %/min before, flat after).
- The 387.2/336.9 ratio sits on two flat levels, one before and one after, with a 34 s ramp between. That is a clean two-state change.

**Instrument checks** [measured]

- Noise variance divided by signal: 0.16 to 0.42 before, 0.16 to 0.33 after, per channel. No change in averaging.
- Unused rows (179.8 nm): 29.9 counts before, 28.8 after.
- Not testable: a shift of the spectrometer's wavelength scale. A window parked on the steep side of a band (387.2 nm sits about 1 nm from the CN band head [recall]) would respond strongly to a shift of a few tenths of a nm. Against it: the windows on narrow argon lines moved little, and a 34 s ramp is not what a mechanical knock looks like. A saved spectrum before and after would settle it.

### 3.3 The event against every logged process variable (script `C_02`; figure `C1`; tables `C_event_process.json`, `C_gauge_offset_episodes.csv`, `C_pid_rate_30s_blocks.csv`)

| Variable | 128 to 188 s | 226 to 286 s | Change at the event | Smallest change I could have seen |
|---|---|---|---|---|
| Pressure (offset episodes removed) | 8.95 mTorr | 9.07 mTorr | +0.12 mTorr (+1.3 %) | about 0.1 mTorr (noise 0.04, plus slow wander) |
| CF4 flow | 25.97 sccm at 188 s | 26.14 sccm at 226 s | on the smooth PID ramp | 0.08 sccm (0.3 %) |
| "Ar" flow (MFC01) | 5.73 | 5.77 | on the ramp | 0.03 sccm (0.5 %) |
| ICP forward / reflected | 100 / 0 W | 100 / 0 W | none | 1 W (logged in whole watts) |
| Bias forward / reflected | 20 / 0 W | 20 / 0 W | none | 1 W |
| ICP match load / tune | 44 to 43 % at 147.2 s; 37 to 38 % at 178.2 s | 43 / 38 % | none during the event | 1 % |
| Bias match | 33 / 33 % | 33 / 33 % | none | 1 % |
| Cooling water | 2.50 L/min, 19.0 C | same | none | |

Not logged at all: DC bias, GV1 position, setpoints, PID state. A change in DC bias at 188 s cannot be ruled in or out.

**What happened at +147 and +178 s.** The ICP match moved one count on each capacitor. More useful is what A called "square dips that are not real pressure": steps of about -0.6 mTorr that also appear on the isolated vacuum-gauge input. I listed all 22 of them. **Every logged match move and every RF on/off falls inside one** (bias match at -164.8, -157.8 and -64.8 s; ICP on at 0.2 s; ICP match at 147.2 and 178.2 s; RF off at 830.4 s). So I read these episodes as a marker of matching-network (or other RF electrical) activity [inferred; the cause is not known]. Their timing during the ICP step:

| Window (s after ICP on) | Episodes | Seconds in episode |
|---|---|---|
| 12 to 141 | 2 | 11 |
| **141 to 252** | **7** | **70** |
| 252 to 548 | 2 | 24 |
| 548 to 616 | 5 | 32 |
| 616 to 828 | 0 | 0 |

- If the episodes do mark matching activity, the electrical load on the RF system was changing most between 141 and 252 s [inferred]. That starts about 45 s **before** the optical event and runs through it.
- The OES channels show nothing at 141 to 187 s beyond their smooth trends (less than 0.7 % inside versus outside the long 141 to 173 s episode).
- This fits "the plasma was changing fastest around the clear". It also fits "the RF system was hunting, and the plasma changed with it". Against the second reading: argon brightness did not jump, which a real change in coupled power would cause. It does not decide between a wafer cause and a chamber cause.
- Side effect: during the 141 to 173 s episode the PID saw a falsely low pressure and added CF4 three times faster than before (0.47 against 0.15 sccm/min). The total extra gas is about 0.2 sccm (under 1 %). Too small to matter here, but it shows the PID is steering on a noisy reading.

**Gas delivered since the valves opened** (a cause nobody had checked). Gas-on was 183 s before ICP on, so the event starts 371 s after gas-on. By then MFC01 had delivered 33 standard cc and MFC04 156 standard cc. If a length of gas line held different gas (purge argon, air, moisture) from the last shutdown, it would be pushed through first, and its tail would arrive as a front smeared by diffusion over roughly 25 to 55 s for a 1.5 to 3 m line [my estimate]. The event's 34 to 38 s ramp is in that range. Limits on this idea: argon emission did not step, so the argon supply did not change; and the nitrogen-like 336.9 nm channel rose at the event, which is the wrong direction for "an air slug ran out". So a simple slug of argon or air does not fit. A slug that carried an oxygen source (moist gas) cannot be excluded: losing an oxygen source lowers F and raises carbon-bearing emission, the same signature as losing the wafer oxide [lit, inferred]. The student's manifold timing decides how seriously to take this (questions).

### 3.4 The interference-minima claim (script `C_03`; figure `C2`; tables `C_minima_*.csv`, `C_mixture_fit_40_185s.csv`)

**What I reproduced.** With my own extrema finder (Gaussian smoothing, most prominent minimum between 20 and 186 s) and my own thin-film calculation:

| Channel (nm) | Minimum at (s) | Depth of the dip | Oxide thickness at the optical minimum (nm) |
|---|---|---|---|
| 420.0 | 105.5 | 14 % | 70.9 |
| 439.4 | 107.0 | 11 % | 74.4 |
| 387.2 | 118.5 | 8.5 % | 64.7 |
| 336.9 | 131.5 | 8.6 % | 52.2 |
| 297.7 | 142.0 | 7.2 % | 45.2 |

- Straight line through the five: **46.6 nm/min, zero oxide at 200 s, 155 nm at ICP on**, scatter 2.1 s. B: 48.8 nm/min, 196 s, 160 nm. Same result.
- Optical constants: scaling silicon's absorption by 0.8 to 1.2 moves the rate only from 46.3 to 46.6 nm/min and the clear time from 199.9 to 200.8 s. The result is **not** sensitive to them. (My first run had a sign error in the phase of the silicon reflection, which gave 31 nm/min. That was a bug, not a sensitivity; corrected, my minima thicknesses agree with B's to 0.2 nm.)
- View angle is the real optical sensitivity: the clear time barely moves (200 to 202 s from 0 to 60 degrees) but the thickness at ICP on climbs from 155 nm (0 degrees) to 165 (30), 177 (45) and 190 nm (60). A steep view angle would make the fit disagree with the F20. The fibre geometry is not known.

**How many choices did B make after looking?** B discloses them (its section 5.2 and caveats). Counted: (1) the extremum rule itself was not fixed in advance; (2) a first version with a noise test that rejected two channels, later corrected; (3) a second version, "last minimum" against "most significant"; (4) the smoothing range, 10 to 30 s; (5) the significance threshold, |t| > 5; (6) the search window, 20 s to the event onset; (7) the five-channel blue/UV subset; (8) the +/-20 % tolerance on the F20 thickness in the chance estimate; (9) the 40 to 180 s range for random minima; (10) the event window, taken from the same run. At least ten, and B says plainly that its p-values are conditional on them.

**Robustness to those choices.** I swept 1,080 variants with my own finder: six smoothing lengths, four window starts, three window ends (180, 186, 188 s), three rules (most prominent, last, first minimum), five channel sets. 84 % give a zero-oxide time inside 188 to 226 s and a starting thickness within 20 % of 148.6 nm. Failures are almost all at 6 s smoothing, where noise makes false minima. So the result does not hang on the rule B settled after looking. One gap: B reports that its "last minimum" rule picks a marginal 656.5 nm wiggle at 187 s and wrecks the eight-channel fit. My finder does not detect that wiggle at any setting, so my sweep does not reproduce that failure and the 84 % is somewhat generous for the channel sets that include 656.5 nm.

**Where the inference is weak**

1. **Wavelength order cannot be separated from emitter type with five channels.** The five channels are not the same kind of emitter. After the event, when optics cannot be acting, 420.0 nm rises with argon (+3.5 %); 439.4 and 297.7 nm fall about 20 %; 387.2 and 336.9 nm fall about 43 %. Different emitters could have their own start-up timing. Shuffling the wavelength labels among all five gives p = 0.017 (2 of 120), the same as B. I then tried shuffling only inside emitter groups, with two groupings: two groups by "nitrogen-like share" (1 of 24, p = 0.042), then three groups by post-event drift (1 of 4, p = 0.25; chosen after seeing the first). In both, the true labelling is the best one, so each p-value sits at the floor of its test. **These tests have no power and prove nothing either way.** The grouping does not predict the order by itself either: the two "mixed" channels have their minima at 107 and 142 s. The time of the minimum tracks the nitrogen-like share with rank correlation 0.70, against 0.90 for the optical thickness; neither is significant at n = 5 beyond what B reported. More channels, or a film thick enough for several fringes, would be needed to test this.
2. **The two agreements are one agreement.** The five minima average 121 s and 61.5 nm. Any straight line through that point with a rate between 35 and 55 nm/min reaches zero inside the event window, and with a rate between 28 and 58 nm/min starts within 20 % of the F20 value. Put simply: if 59 % of the film is gone at 121 s, the rest is gone at 206 s. So "it hits the F20 thickness and the event time" is a single coincidence in the position of the dips, not two independent confirmations.
3. **How likely is that coincidence by chance?** If the blue/UV dip were a start-up transient with its centre anywhere between 60 and 160 s, and the five channels scattered about it as observed (16 s), the line would hit both targets in 2 to 3 % of cases, or 12 to 15 % if the analyst is also free to drop one channel. With five fully independent random times it is 0.1 to 2 %. So the honest range is **about 2 to 15 %, depending on the null and on how much freedom is counted**. B's "about 6 %" is inside it. This is suggestive. It is not a confirmation.
4. **The model misses the maxima.** B already listed this: of the maxima the same model predicts in the same channels, one is 23 s early and two are not seen. All are in the first 80 s, where start-up dominates.
5. **Size.** The dips are 7 to 14 % deep, close to the largest swing optics allows if nearly all the collected light is backed by the wafer (20 to 25 %). The only published measurement of such fringes in OES lines is 2 % or less, in a different geometry, and the same paper saw none on an inductive tool viewed from the side [lit]. A fibre looking straight down is the favourable case, so large fringes are possible. No published number supports them.

**What did not break.** The 420.0, 439.4 and 387.2 nm minima are not explained by mixing an argon-like and a nitrogen-like time course (table `C_mixture_fit_40_185s.csv`). Each has its own timing. Something makes these channels dip at different, ordered times. Thin-film optics is one candidate; separate chemistry for each emitter is the other.

**Verdict:** a reproducible pattern that thin-film optics explains well and that cannot yet be told apart from start-up chemistry. A bare-silicon run (no fringes allowed) and a thicker oxide (more than one fringe) are the tests. Analysis cannot do more with this run.

### 3.5 The rate (script `C_04`; figure `C3` panel c; tables `C_rate_vs_bias_phase.csv`, `C_F_balance_ion_flux.csv`)

**What can be said without interpretation.** If the wafer was clear at RF off, the mean rate over the ICP step was at least 148.6 / 830 s = 10.7 nm/min, or 9.0 nm/min over all 994.5 s of plasma. The F20 does not show a full clear, so even this floor is soft (about 9.7 nm/min allowing 15 nm left).

**If the event is the clear.** B's 39 to 47 nm/min divides 148.6 nm by 188 to 226 s. That counts only the ICP step. The wafer had already sat for 166 s in a 20 W bias-only plasma. Twenty watts on a 100 mm holder is 0.25 W/cm2, which is an ordinary power density for capacitive reactive ion etching, and capacitive CF4 etchers are reported at about 40 to 60 nm/min for oxide [lit; their power and pressure were not seen, so linking those rates to our power density is my inference]. The bias-only glow was about 19 times dimmer than the ICP plasma at 750.6 nm, and the pressure swung from 6.6 to 1 to 8 mTorr, so its etch rate is unknown. It could be near zero or comparable to the ICP phase.

| Bias-only rate as a fraction of the ICP-phase rate | ICP-phase rate (nm/min) | Oxide removed before ICP on (nm) |
|---|---|---|
| 0 (B's assumption) | 39 to 47 | 0 |
| 0.25 | 33 to 39 | 23 to 27 |
| 0.5 | 29 to 33 | 40 to 46 |
| 1.0 | 23 to 25 | 63 to 70 |

- B's argument that the bias-only phase removed little is the fringe line extrapolating to 155 to 160 nm at ICP on. If the fringes are real, that limits the bias-only removal to under about 27 nm (B's 95 % lower bound of 122 nm). If the fringes are not real, there is no limit.
- With full bias-phase etching the rate is 23 to 25 nm/min, close to the old SOP's 20.9 nm/min for blank oxide. So **part of the "three times faster than expected" may be bookkeeping**: which seconds count as etch time.

**Does physics allow about 44 nm/min?** Yes, and it allows 15 nm/min equally.

- Ion flux times etch yield needed: 0.26 mA/cm2 for 44 nm/min; 0.09 for 15 nm/min. A 100 W source in a 12 litre chamber can plausibly deliver a few tenths of a mA/cm2 [my estimate, order of magnitude]. With 0.25 W/cm2 of bias the ion energy would then be several hundred volts, where yields near one oxide unit per ion are normal [recall].
- Published tools give 94 to 114 nm/min at 500 W ICP plus 100 W bias in CF4/O2, and 72 nm/min at 600 W plus 20 W in CHF3/Ar [lit]. Nothing is published at 100 W plus 20 W. Scaling down lands anywhere from about 15 to 50 nm/min.
- One thesis on a similar small ICP could not get repeatable CF4 results below 50 W bias and 15 mTorr [lit]. This recipe sits in that corner. Expect run-to-run scatter.
- **DC bias is the missing number.** It is on the Biasing screen and is not in the data log.

**What could make today faster than the old numbers** (none shown): continuous bias today against possibly pulsed bias before; the older numbers being total thickness over total time on wafers that had already cleared; the 7.65 nm/min coming from a different recipe; a drier or differently seasoned chamber. And one that makes today only look faster: the bias-only phase above.

### 3.6 "F falls at the clear" (tables `C_F_balance_ion_flux.csv`; literature update section 2)

For a 100 mm wafer [my arithmetic]:

| Oxide rate (nm/min) | F used by the oxide (sccm of F atoms) | F used by silicon at the same nm/min | Extra F sink when silicon is exposed | Oxygen released by the oxide (sccm of O atoms) |
|---|---|---|---|---|
| 15 | 0.39 | 0.88 | 0.49 | 0.19 |
| 25 | 0.64 | 1.46 | 0.82 | 0.32 |
| 44 | 1.13 | 2.57 | 1.44 | 0.57 |

- The feed carries about 104 sccm of F atoms bound in CF4. Only a small part is freed. If each free F atom costs 100 to 200 eV of the 100 W, the supply is 7 to 14 sccm of F atoms [order-of-magnitude estimate].
- Then exposing silicon at 44 nm/min removes 10 to 21 % of the free fluorine. The observed fall is 20 to 25 %. At 15 nm/min the same arithmetic gives 3.5 to 7 %.
- Two things push the same way at a clear: silicon takes 2.3 times more fluorine per nm than oxide, and the oxide stops releasing oxygen, which in CF4 frees fluorine from carbon [lit].
- So **the direction is what the loading literature expects, and the size fits a fast etch better than a slow one.** That is support for the early-clear reading. It is not proof, for three reasons: the windows are not confirmed to be fluorine (the plasma was nitrogen-rich, and nitrogen band emission may sit under 656, 685 and 703 nm [recall]); the 297.7 nm "CO" window did not fall (it may also be a nitrogen band [recall]); and losing any other oxygen source would give the same signature.
- A consistency point in favour: if silicon stays exposed, fluorine should stay low for the rest of the run. It does (figure `C3` panel a).

### 3.7 After the event: drift, the pressure sag, and a hidden late clear (script `C_04`; figure `C3` panels a, b; tables `C_post_event_slopes.csv`, `C_late_clear_slow_step_limits.csv`)

- From 240 s to RF off: Ar 750.6 +19.7 %, Ar 706.9 +15.5 %, CF4 flow +15.9 %, gauge reading -9.8 %, 703.4/706.9 -19.5 %, 685.3/750.6 -34.1 %, 336.9 nm about -44 %. [measured]
- The F/Ar ratios fall almost in a straight line (after a linear fit, the smoothed residual stays within +/-1 % for 703.4/706.9). They do not follow the PID flow or the gauge: fitted exponents are 0.0 for flow and about 0.1 for the gauge reading.
- 685.3 nm falls faster than 703.4 nm, and 656.5 nm faster still. That is what a decaying nitrogen-like background under those windows would do [inferred]. So part of the "F/Ar drift" is probably not fluorine.
- **The pressure sag (+6.5 to +10 min) has almost no optical correlate.** A real 20 % pressure drop would be expected to move argon emission by much more than the 1.4 % seen [inferred from general discharge behaviour; not measured on this tool]. I read the sag as mostly gauge or read-out behaviour [inferred]. It weakens A's hint that something happened to the gas there. It also means the PID spent the run chasing a reading that may be wrong, so the true pressure probably rose with the flow.
- **Could a late clear at the old rates hide in the drift?** I searched 5 to 12.7 min for a slow downward step (10 to 90 % width 40, 110 or 180 s) on top of a cubic drift, with a family-wise threshold from block-resampled residuals.

| Ratio | Width 110 s: largest fall between 6.7 and 12.3 min / 95 % family-wise limit | Width 180 s: largest fall / limit |
|---|---|---|
| 703.4 / 706.9 | 0.8 % at 9.3 min / 1.6 % | 1.6 % at 9.3 min / 3.4 % |
| 685.3 / 750.6 | 0.7 % at 9.5 min / 1.6 % | 1.4 % at 9.5 min / 3.3 % |
| 685.3 / 706.9 | 1.0 % at 9.3 min / 2.0 % | 1.7 % at 9.3 min / 3.9 % |

  Larger values (1.2 to 3.7 %) appear only at 5.0 min, the edge of the search window right after the event, and belong to its tail. The small dip near 9.3 to 9.5 min is half the detection limit. It sits inside the pressure-sag window, and it is the size the fitted gauge sensitivity would give for that sag. It is not evidence of a clear, and it cannot be fully dismissed either: 9.9 min is where 15 nm/min would clear.
- Meaning: a late clear with normal uniformity would have to change F/Ar by less than about 2 % (or 3 to 4 % if smeared over 3 minutes) to escape. The loading arithmetic above expects 3.5 to 7 % at 15 nm/min. So **a late clear is disfavoured, moderately.** The argument assumes the windows respond to fluorine, silicon etches about as fast as oxide in CF4, and the drift is smooth. It would fail if the fibre and the chemistry were both blind to the wafer, which the size of the early event argues against.

### 3.8 Scorecard: which story explains which observation

| Observation | H1: event = oxide clear, fringes real | H2: event = chamber / gas / wall transient; wafer cleared later | H3: instrument or operator |
|---|---|---|---|
| Two-level change in 34 to 38 s, argon barely moves | Fits (clear across a wafer with 145 to 152 nm) | Needs a threshold process off the wafer; none identified | Does not fit a knock or a setting change |
| F windows fall and stay low | Fits (silicon is a lasting sink) | Fits only if a lasting oxygen source ran out | Not explained |
| Size of the F fall about 20 % | Fits a fast etch (10 to 21 % expected) | No prediction | No prediction |
| 387.2 nm up 61 to 67 % | Plausible (carbon no longer removed by oxide oxygen); no source documents it at an oxide clear | Same mechanism with a different oxygen source | A wavelength shift could do it |
| 297.7 nm "CO" does not fall | Does not fit, unless the window is a nitrogen band | Neutral | Neutral |
| Blue/UV dips in wavelength order, 105 to 142 s | Fits; line hits F20 thickness and event time (one coincidence, 2 to 15 % by chance) | Needs emitter-specific start-up chemistry that happens to be ordered | Not explained |
| Argon stops rising at the event | Fits (fringes end at their maximum) | No prediction | Not explained |
| Matching network busy 141 to 252 s | Fits loosely (plasma changing around the clear) | Fits loosely (plasma changing for any reason) | Neutral |
| Nothing at 7 to 12 min above about 2 % | Fits | Needs the clear to be invisible to OES | Neutral |
| Pressure reading sags 6.5 to 10 min | Not explained; probably the gauge | Would fit a late clear only if real; no optical sign that it is | Fits (read-out) |
| Rate 23 to 47 nm/min against 7 to 21 before | Needs a reason (CW bias, bias-only phase, old numbers wrong) | No problem | Neutral |
| F20 "0.0" at three spots | Fits | Fits | Neutral |

H1 explains the most with the fewest extra assumptions. It has not been tested against anything it could fail.

---

## 4. Corrections to A, B and the brief

1. **Wafer size.** 100 mm, not 150 mm (manual: substrate holder 100 mm; tool accepts up to 150 mm). A's oxide-flow estimate used 100 mm and stands.
2. **B's "two lines of optical evidence and one of chemistry".** B already says they are not independent. Stronger: the minima line's agreement with the F20 thickness and with the event time is one coincidence (section 3.4), and the argon-pair fit shares the 420 nm channel with it. Count it as one optical observation.
3. **B's rate.** Replace "about 39 to 47 nm/min" with "23 to 47 nm/min if the event is the clear, depending on what the 166 s bias-only phase removed". B's Session 2 prediction (54 to 70 nm left after 120 s) inherits the same assumption.
4. **A's "pressure never reached the setpoint".** True of the reading. The gauge is at 0.1 % of full scale, its read-out steps by 0.6 mTorr whenever the RF system is active, and its largest excursion (the sag) has no optical correlate. Do not treat the logged pressure as the true pressure to better than about 1 mTorr.
5. **A's "square dips" (section 5.2).** They are tied to RF and matching activity: every logged match move and RF switch sits inside one. A reported the PRES1 correlation and did not connect it to the match.
6. **Photo 29 ("11:34").** The taskbar in the photo is the PC clock. Scope View was opened between 11:34:00 and 11:34:59 PC, that is 118 to 178 s after ICP on, before the event. Photo 28 (PC 11:32, countdown 13:30) is 20 s after ICP on.
7. **B's argon step sizes** depend on the ramp model (section 3.2). The robust statement is the slope change, not a step.
8. **The lab notebook** (`lab_sessions/2026-12-02.md`) was written before this audit and still carries B's "39 to 47 nm/min" and the "54 to 70 nm left after 120 s" prediction without the bias-only caveat. Its own header says this audit overrides it. I did not edit it. Use section 3.5 and the table in 5.3 here instead.

---

## 5. Session 2 plan

Constraints: one 3-hour session, one pump-down (72.6 min to gas-on in Session 1; two pump-downs do not fit), no load lock, one wafer type (about 149 nm thermal oxide) plus bare silicon. SOP safety and shutdown rules override everything here. The only recipe change the SOP allows is the "Do process" time; get the professor's agreement for a short run.

### 5.1 What has to be decided, and which run decides it

| Question | Run that answers it | Pump-downs |
|---|---|---|
| Q1. Was the oxide really thinning at about 44 nm/min in the ICP step? | Interrupted run on a fresh oxide wafer, thickness measured afterwards | 1 |
| Q2. Does the event recur, and does the wafer read clear just after it? | Through-clear run stopped about 60 s after the predicted event | 1 |
| Q3. Do the dips and the event appear with no oxide on the wafer? | Bare-silicon control (the Session 1 wafer costs no new wafer) | 1 |
| Q4. How much does the 20 W bias-only phase etch? | Controlled by keeping it short in every run; measured directly by a bias-only run if still needed | 0 to 1 |
| Q5. Is the Session 1 wafer clear, edge included? | F20 with a fresh baseline and a bare-silicon reference | 0 |

### 5.2 Before pump-down (no pump-down cost; do these first)

1. **Session 1 wafer.** Look at it under good light and photograph it: uniform grey, or a coloured ring or patches. Then F20 with a **fresh baseline**: the five plan positions plus four points 5 to 10 mm from the edge. Write position, thickness and goodness of fit for each.
2. **Bare-silicon reference.** In the same sitting, measure a bare silicon wafer with the same oxide recipe and write what it reports. That number is what "clear" looks like on this F20.
3. **Fresh oxide wafer (wafer 2).** Same five positions plus four edge points, fresh baseline, positions sketched so the after-etch map can use the same spots.
4. **Weigh wafer 2** if an analytical balance reading 0.1 mg is available. 100 nm of oxide on a 100 mm wafer is about 1.7 mg. Mass loss is an independent whole-wafer check and, later, the only cheap way to see silicon over-etch. Skip if no such balance exists.
5. Photograph **Scan Setup** (exposure, scans), **where the fibre enters the chamber**, **what the wafer sits on** (bare holder, ring, clamp), and the **gas manifold**.
6. Manifold: channel 4 back to CF4 (it was left on Ar after the purge; see the warning at the top of `lab_sessions/2026-12-02.md`). Write the time you switch it.
7. Leave all ten OES wavelengths, the window size, the exposure and the background procedure exactly as in Session 1. Optional, wavelength only, names untouched: point the two unused rows at 777.2 nm (atomic oxygen, expected to fall when an oxide source goes) and 288.2 nm (atomic silicon). Both are assignments by position [recall].

### 5.3 The first run: interrupted etch with a short, timed bias-only phase

- Recipe: Save As copy of `S1_SiO2_10MIN_2026` with step 15 "Do process" = **2 min 00 s**. Name it for what it is (for example `S2_SiO2_2MIN_2026`). Read the units in the dialog before typing. Nothing else changes. PID stays on, as in Session 1.
- Pump down as in Session 1 and isolate the gauge at about 1e-4 Torr, so the chamber state matches. Write the base pressure and the time since the lid closed.
- **Keep the bias-only phase short and time it.** In Session 1 the bias was on for 166 s before the ICP, while GV1 was opened and closed. That phase is the largest uncontrolled variable in the rate. The SOP has GV1 **fully open** from the turbo start until the recipe reaches "USER close GV1", and then says to close it slowly until the pressure reaches about 1e-2 Torr and not to touch it afterwards. Follow that. Do not pre-close GV1 before Run. What made Session 1 long was the wait before closing (the pressure sat at 1 mTorr for about 80 s; the closing itself took 23 s). So: start closing GV1 as soon as the step appears, close it steadily in one go without re-opening, and expect a bias-only phase of roughly 30 to 60 s. Write three times: bias on (first glow), ICP on, RF off. The data log will confirm them. A gas-only rehearsal to find the GV1 position beforehand would shorten it further, but that is a change of procedure and needs the professor's approval first (questions).
- Stop is automatic at the end of step 15. Do not stop by hand on the OES trace.
- During the run: photograph the Biasing screen once (DC bias) and the Gas screen once. No snapshots or dialog clicks in OES Capture unless the snapshot test was done and came out clean; a photo of Scope View is safe (Session 1 showed opening it does not disturb the log).
- After shutdown and vent: F20 at the same nine points with a fresh baseline taken within 15 minutes, bare-silicon reference again, weigh again.

**Predictions** (centre thickness left, from 148.6 nm; `tables_C/C_session2_predictions.csv`; figure `C3` panel d)

| Story | Left after 120 s ICP, bias-only 20 s | Same, bias-only 60 s | Same, bias-only 166 s (as Session 1) |
|---|---|---|---|
| H1: event was the clear, bias-only etches nothing (39 to 47 nm/min) | 55 to 71 nm | 55 to 71 | 55 to 71 |
| H1b: event was the clear, bias-only etches like ICP (23 to 25 nm/min) | 90 to 96 nm | 73 to 80 | 29 to 40 |
| H2: clear was late (10.75 to 20.9 nm/min, with or without bias-only etching) | 100 to 127 nm | 86 to 127 | 49 to 127 |

With a bias-only phase as long as Session 1's the three stories overlap and the run decides nothing. At 60 s or less they separate. That is why the bias-only time has to be kept short and written down.

**Go / no-go reading of the result.** Use the measured bias-only time. Two numbers are worth computing from the result: the rate if the bias-only phase did nothing, (148.6 - left) / ICP seconds x 60; and the rate if it etched like the ICP phase, (148.6 - left) / (ICP + bias-only seconds) x 60. The true ICP-phase rate lies between them.

| Centre thickness left after 120 s ICP | if bias-only was about 20 s | if bias-only was about 60 s | Meaning | Next session |
|---|---|---|---|---|
| Fast | 45 to 75 nm | 45 to 72 nm | The ICP step etches at about 37 to 52 nm/min. The Session 1 event was the clear, and the bias-only phase did little. | Through-clear run, section 5.4 A |
| Middle | 75 to 96 nm | 72 to 81 nm | Overall rate about 22 to 37 nm/min. Consistent with the Session 1 event being the clear **only if** the bias-only phase removed a good part of the film that day. Still a valid measured rate. | Through-clear run timed from this rate (A) |
| Slow | more than 100 nm | more than 86 nm | The Session 1 event was not the clear, under either way of counting the bias-only time. | Bare-silicon control, section 5.4 B, before any more oxide wafers |
| Too fast | under 45 nm | under 45 nm | Faster than Session 1 implied. Check the times and the map before believing it. | Repeat |

Between the "middle" and "slow" bands there is a gap of only 4 to 5 nm, about the spread of the five-point map (145 to 152 nm before etching). A result in that gap is "too close to call"; treat it as "middle" for planning and let the through-clear run decide. For a bias-only time between 20 and 60 s, interpolate the band edges.

Extra checks from the same run, at no cost:

- **Do the dips repeat?** If the 420.0 and 439.4 nm minima fall near 105 s again and the measured thickness at 120 s is 45 to 75 nm, the fringe mapping (minimum at about 71 to 74 nm) is confirmed directly. If the dips repeat but the thickness is above 98 nm, the dips are start-up behaviour and the fringe reading is refuted.
- **Edge against centre** from the nine-point map gives the uniformity, which sets how wide a clear should be.
- **Seasoning index:** 336.9/750.6 at 60 s (1.10 in Session 1, falling to 0.85 at 4 min and 0.39 at RF off) and the base pressure.

Why not other first runs:

- *Bare-silicon control first.* It tests whether the event is wafer-related and costs no wafer. But it yields no rate, and the rate is what the quarter needs. It goes second if the interrupted run fails.
- *Through-clear repeat first.* It tests repeatability of the event, and a clear wafer afterwards would support H1. But a floor reading gives no rate, and if the event is a first-run chamber transient it would repeat anyway. It goes second if the interrupted run passes.
- *Same recipe twice in one pump-down.* Not a repeat: there is no load lock, so the second run would be on the same wafer in a chamber the first run has already conditioned (walls warm, adsorbed air gone). It is a different experiment (below), and it destroys the thickness measurement after the first stop. Reproducibility on this tool can only be judged across pump-downs, first run after a vent each time.

### 5.4 Sessions 3 and 4 (which one depends on the Session 2 result)

**A. Through-clear with a short over-etch** (if Session 2 gave 45 to 98 nm). Fresh oxide wafer, same recipe, "Do process" = predicted clear time from the Session 2 rate plus 60 s (about 4 min 30 s if the rate is 44 nm/min). Bias-only short and timed. Expect: the same two-level change at thickness / rate; F20 at the bare-silicon reference level at all nine points; mass loss equal to the oxide plus a little silicon. If the snapshot test is clean, save one spectrum 30 s before the predicted event and one 30 s after: those two files settle the line identities and the wavelength-shift question. Pass: event time within 15 % of prediction and all points at the reference level.

**B. Bare-silicon control** (if Session 2 gave more than 98 nm; otherwise after A). Re-use the Session 1 wafer. Same recipe, 5 min. If the blue/UV dips and the 188 to 226 s change appear with no oxide on the wafer, they are chamber behaviour and H1 is dead. If they are absent, they belong to the oxide.

**C. Two ignitions on one wafer** (optional, one pump-down; this is the legitimate use of a second run without venting). Fresh oxide wafer; run 2 min; RF off with gas and pumping as the recipe leaves them; wait 3 minutes; run again for 4 min. If the event belongs to the wafer it should come when the remaining oxide runs out, about 70 to 110 s into the second run for H1. If it belongs to the chamber it should come at about 190 s again or not at all. The second ignition also shows what a conditioned chamber does to the first two minutes. Cost: no thickness after the first stop.

**D. Fixed flow against PID** (after the rate is settled). One run with Pressure Control off and flows fixed at 25 and 5 sccm, GV1 set by hand. The PID in Session 1 integrated a noisy, possibly drifting gauge and moved both flows 20 % in 14 minutes. For a 3 to 5 minute etch a fixed-flow run may be steadier. This needs the professor's agreement, because the recipe turns the PID on by itself.

**E. Bias-only test** (only if Session 2 lands in the "middle" band and the question stays open). Oxide wafer, bias on for 166 s at about the Session 1 pressures, no ICP; measure what was removed.

Order of preference: Session 2 as in 5.3; then A or B by the table; then the other one; then C or D.

### 5.5 Channels, exposure and spectra

- Do not change the ten wavelengths or the exposure until a through-clear run and the control are done. Comparability is worth more than optimisation now.
- Do not raise the exposure: 420.0 nm reached 60 % of full scale at ignition.
- Line identities need spectra. Cheapest: one sharp photo of Scope View at about 60 s in every run (safe). Better: saved snapshots, once the plan's snapshot test (rows per minute before and after test snapshots, in the dark during pump-down) shows the log is not disturbed.
- Record the Scan Setup once. The exposure is still unknown.

### 5.6 What PLASMICON auto-endpoint needs before it is switched on

Not this month. The list, in order:

1. **A validated signal.** At least three through-clear runs on different days in which the same rule fires once, within 10 to 15 % of thickness / rate, and one bare-silicon control in which it never fires. Line identities checked on saved spectra.
2. **A rule that survives drift.** A level rule on F/Ar fires on drift alone (B, section 9). Use a ratio threshold only with an arming delay of at least 60 to 90 s and a threshold set from several runs. PLASMICON's Wait For has no smoothing, hold time or self-reference [manual, via B], so smoothing has to come from scan averaging in OES Capture, which changes the sample rate and must be tested.
3. **Proof that the recipe engine sees the channels.** Read-only check in the Expression Builder that the custom-named OES rows are selectable tags (Cancel, never OK).
4. **A hard stop that does not depend on the OES.** A Wait For expression that never becomes true holds the step open. And the data log shows that PLASMICON **keeps the last OES value when the scan stops**, so a dead OES link looks like a steady signal and the step would never end. Requirements: a maximum-time limit inside the recipe if the software has one (ask Plasmionique; none is documented), otherwise an operator with a timer and a written abort procedure; the OES COMM alarm unshelved; the water and gas alarms unshelved.
5. **Dry tests with nothing at risk.** First on a tag that cannot hurt (a pressure or a dark OES row) to learn how Wait For behaves on a single-sample crossing, on NaN and on a never-true expression. Then on a blanket oxide wafer where over-etch is harmless, with the operator's timer at 1.3 times the expected clear time.
6. **An over-etch step** of fixed time after the trigger, sized from the measured centre-to-edge spread.
7. **A steady process.** Short, timed bias-only phase; pressure control that is not chasing gauge noise; DC bias written down each run.
8. **Sign-off** by the professor and an SOP entry. Never unattended.

---

## 6. Caveats on this audit

- One run. I can show what the data do not exclude; I cannot show what would repeat.
- My thin-film constants for silicon were typed from memory (they reproduce B's minima to 0.2 nm, so the two calculations agree, but they share the same kind of source).
- The emitter groups in section 3.4 are defined from post-event behaviour, and the second grouping was chosen after seeing the first. Both restricted shuffles sit at the floor of their tests; they say the tests have no power, not that the order is random or that it is real.
- The loading arithmetic uses an assumed energy cost per fluorine atom (100 to 200 eV) and an assumed Si:SiO2 selectivity near 1. Both are rough.
- The reading of the offset episodes as matching activity, and of the pressure sag as a gauge effect, are inferences from timing.
- Band positions for nitrogen under the "F", "H" and "CO" windows are from memory and were not verified in an opened table today.
- The diffusion estimate for a gas-line front assumes line lengths and pressures I do not know.

---

## QUESTIONS FOR STUDENT

Only what the files cannot answer.

1. **11:34 to 11:36 PC.** After opening Scope View at 11:34, what did you click or touch before 11:36: Trend View, zoom, Get Background, a snapshot, the fibre, the spectrometer box, GV1, anything on the chamber? "Nothing" is a useful answer.
2. **GV1 and step 8.** Was GV1 partly closed when you pressed Run? Why was it opened fully and closed again? Did step 8 move on by itself at about 8 mTorr, or did you press something? This decides how to keep the bias-only phase short next time.
3. **The fibre.** Where does it attach: on top of the ICP source looking straight down at the wafer, at an angle, or at a side window? A photo.
4. **Under and around the wafer.** Does the 100 mm wafer sit directly on the holder? Is there a clamp, a ring, a carrier wafer or a quartz or ceramic plate around it? What is that part made of? (Another oxide or silicon surface near the wafer could clear at its own time.)
5. **The gas lines.** At what time today did you switch manifold channel 4 from Ar to CF4, and was the line pumped or flushed afterwards before the recipe? What gas was the MFC01 line last used with? (This tests the gas-line idea in section 3.3.)
6. **Session 1 wafer.** What does it look like? Which three spots were measured? What is the F20 model (label or wavelength range)?
7. **Scan Setup.** Exposure time and number of scans during the run.
8. **Old rates.** For 7, 12.7, about 15 and 20.9 nm/min: was oxide left and measured, or was it thickness over total time on a wafer that came out clear? Was RF pulsing on? Did those runs also have a long bias-only phase?
9. **Metrology.** Is there an analytical balance reading 0.1 mg, a profilometer, or an ellipsometer you may use?
10. **Permissions.** Will the professor allow (a) a 2-minute "Do process", (b) a gas-only rehearsal to set GV1 before the run, (c) later, one run with Pressure Control off?
11. **Wafers.** How many wafers are left in the same box?

---

## 7. Files

Report: `C_AUDIT_AND_NEXT_STEPS.md` (this file). Literature: `../../research/LIT_REVIEW_UPDATE_2026-12-02.md`.

Scripts (`scripts_C/`; Python 3.14, numpy, pandas, scipy, matplotlib; run with `python -P scripts_C/<name>.py "<raw folder>" "<this folder>"`; inputs are the three raw files only; the DATALOG user line is skipped):

| Script | Does |
|---|---|
| `C_00_common.py` | Loaders, channel map from the CSV header, helpers |
| `C_01_recompute_basics.py` | Hashes, plasma times, one-stream check, quantisation and noise before and after, raw-channel changes |
| `C_02_event_vs_process.py` | Ramp fits, process variables and detection limits, offset episodes, gas delivered; figure C1 |
| `C_03_minima_null.py` | Own extrema finder, thin-film optics, 1,080-variant sweep, permutation and random-minima nulls, mixture test, lever arm, optics sensitivity; figure C2 |
| `C_04_alternatives.py` | Post-event slopes, slow-step search, rate against bias-only phase, F balance, gas-line front, Session 2 predictions; figure C3 |

Figures (`figures_C/`):

| File | Shows |
|---|---|
| `C1_event_vs_process.png` | The event against raw channels, ratios, pressure, flows, match positions, RF power and the read-out offset episodes |
| `C2_minima_null_and_multiverse.png` | The dips and my minima; the lever arm; null probabilities; the 1,080-variant sweep |
| `C3_alternatives_quantified.png` | Post-event drift; slow-step limits; rate against bias-only etching; Session 2 predictions |

Tables (`tables_C/`): `C_basics.json`, `C_noise_quantisation_before_after.csv`, `C_event_raw_channels.csv`, `C_event_ramp_fits.csv`, `C_event_process.json`, `C_gauge_offset_episodes.csv`, `C_pid_rate_30s_blocks.csv`, `C_minima_audit.json`, `C_minima_multiverse.csv`, `C_minima_null_probabilities.csv`, `C_minima_optics_sensitivity.csv`, `C_mixture_fit_40_185s.csv`, `C_post_event_slopes.csv`, `C_late_clear_slow_step_limits.csv`, `C_rate_vs_bias_phase.csv`, `C_F_balance_ion_flux.csv`, `C_session2_predictions.csv`, `C_alternatives.json`.
