# Session 1 (2026-12-02) analysis: index

Three reports on one plasma run. **A** = timeline and process, **B** = OES endpoint signals, **C** = independent audit of A and B plus the Session 2 plan. **C overrides A and B wherever they disagree.** The raw data are the three files in `../../../Session 1 12-2-26/` (read-only). C recomputed everything from those three files alone; A and B also used the session photos, and B the archive spectra.

## What to read first

1. `C_AUDIT_AND_NEXT_STEPS.md` section 1: the verdict table and "the five biggest claims".
2. `figures_C/C1_event_vs_process.png`: the 188 to 226 s event against every logged variable.
3. `C_AUDIT_AND_NEXT_STEPS.md` sections 5.2 and 5.3: what to do in Session 2 and how to read the result.
4. `figures_C/C3_alternatives_quantified.png`: rate against bias-only etching, and the Session 2 predictions.
5. `../../lab_sessions/2026-12-02.md`: the lab notebook, already revised to the audit (sections 8 and 13).
6. `figures_B/B00_one_page_summary.png`: B's one-page picture of the run (drawn before the audit).
7. `B_ENDPOINT_SIGNAL_ANALYSIS.md` sections 1, 4 and 5: the event and the fringe idea in detail.
8. `C_AUDIT_AND_NEXT_STEPS.md` sections 3.4 and 3.5: why the fringes are "plausible" only and the rate is 23 to 47 nm/min.
9. `A_TIMELINE_PROCESS_QA.md` sections 1, 3 and 4: what happened when, and the pump-down times.
10. `../../research/LIT_REVIEW_UPDATE_2026-12-02.md` section 1: what the literature changes, in seven lines.

## Superseded by the audit (do not quote from A or B)

- B's rate "39 to 47 nm/min" and its prediction "54 to 70 nm left after 120 s": both assume the 166 s bias-only phase etched nothing. Use **23 to 47 nm/min if the event is the clear** and the tables in C section 5.3.
- B's "two lines of optical evidence": one observation; chance level 2 to 15 % (replaces "p about 0.02 to 0.04"). Interference is plausible, not established.
- B's argon step sizes ("5 % or less"): model-dependent; the robust statement is a slope change.
- Line names (F, CN, N2, SiF, CO) in A, B and every table: window labels only. No spectrum was saved.
- A's "pressure never reached the setpoint" and "pressure sag": true of the gauge reading only (good to about 1 mTorr).
- Old literature review "F rises slightly at clear": no source. Wafer size is 100 mm, not 150 mm.
- C section 5.2 item 6 says manifold channel 4 "was left on Ar". The student has since confirmed that **all manifold handles are set to OFF when the tool is idle**. The action is unchanged: set channel 1 = Ar and channel 4 = CF4 before the run.

## Reports

| File | What it is |
|---|---|
| `README.md` | This index |
| `A_TIMELINE_PROCESS_QA.md` | Agent A: file audit, 47-event timeline, pump-down, process stability, data quality |
| `B_ENDPOINT_SIGNAL_ANALYSIS.md` | Agent B: channel behaviour, the 188 to 226 s event, fringes, ratios, endpoint-rule prototypes |
| `C_AUDIT_AND_NEXT_STEPS.md` | Agent C: independent recomputation, verdict on 21 claims, corrections, Session 2 to 4 plan, questions for the student |

## A: timeline and process

Time zero in A's tables: ICP enable flag, 11:32:01.7 (0.2 s after B's and C's).

| File | What it is |
|---|---|
| `scripts/A_common.py` | Loaders and helpers shared by the A scripts |
| `scripts/A_01_build_tables.py` | Builds every table in `tables/` from the raw files |
| `scripts/A_02_figures.py` | Draws the six A figures |
| `figures/A_fig1_day_overview.png` | Whole day from 09:25: pressures, flows, RF, valves |
| `figures/A_fig2_pumpdown.png` | Pump-down curve with milestones (72.6 min to gas-on) |
| `figures/A_fig3_plasma_stack.png` | Plasma period overview: pressure, flows, RF, match, OES |
| `figures/A_fig4_pid_pressure.png` | Pressure reading against the setpoint and the PID flow ramp |
| `figures/A_fig5_gv1_handoff.png` | Start-up: gas on, bias on, GV1 opened and closed, ICP on |
| `figures/A_fig6_data_quality.png` | Sampling, gaps and agreement of the three OES records |
| `tables/aligned_1s.csv` | 9,727 data-log rows 09:25 to 12:07 with phase, time-since-ICP columns and validity flags |
| `tables/A_oes_trend_0p5s.csv` | The 0.5 s Trend export (2,567 rows) with real-wavelength column names |
| `tables/channel_map.csv` | Stale channel name to stored wavelength, per file (A's copy) |
| `tables/events.csv` | 47 timeline events with evidence, basis and uncertainty |
| `tables/process_summary.csv` | The process numbers quoted in report A |
| `tables/A_window_stats.csv` | Mean, spread and range of each variable in each named time window |
| `tables/A_recipe_steps.csv` | Recipe steps as timed from the log |
| `tables/A_pumpdown_milestones.csv` | Pump-down milestone times |
| `tables/A_oes_data_quality.csv` | Per-channel signal level, noise and dark offset |
| `tables/A_oes_crosscheck.csv` | Checks that the CSV, Trend and data-log OES values are the same stream |
| `tables/A_file_audit.csv` | Rows, time span, gaps and duplicates for each raw file |
| `tables/A_key_numbers.json` | Key times and durations in machine-readable form |

## B: OES endpoint signals

Scripts run in the order listed. The `b0x_log.txt` files are the printed output of the script with the same number.

| File | What it is |
|---|---|
| `scripts_B/b00_common.py` | Loaders, channel map, timeline, thin-film optics, helpers |
| `scripts_B/b01_load_align.py` | One-stream check, plasma times, tidy tables |
| `scripts_B/b02_channel_characterization.py` | Channel behaviour and correlations (figures B01, B04) |
| `scripts_B/b04_ratios.py` | Ratio comparison (B section 7) |
| `scripts_B/b05_fringes.py` | Fringe expectation, minima in wavelength order, late-clear fringe test (B03, B05, B06, B07) |
| `scripts_B/b05b_ar_ratio_fringe_fit.py` | Thin-film fit of the argon pair with robustness sweep (B11) |
| `scripts_B/b06_transitions.py` | Changepoint and step detection (B02, B08) |
| `scripts_B/b07_endpoint_algorithms.py` | Endpoint-rule prototypes and sensitivity (B09, B10) |
| `scripts_B/b08_summary_figure.py` | One-page summary figure (B00) |
| `figures_B/B00_one_page_summary.png` | One-page summary of the run |
| `figures_B/B01_all_channels_normalized.png` | All channels and process variables against time since ICP on |
| `figures_B/B02_key_ratios_changepoints.png` | Six ratios with changepoints and thresholds |
| `figures_B/B03_zoom_event_and_fringes.png` | First 5 minutes of every channel with observed and predicted extrema |
| `figures_B/B04_correlation_heatmap.png` | Channel correlations: raw, slow part, fast part |
| `figures_B/B05_fringe_expectation.png` | Reflectance against thickness; early- and late-clear predictions |
| `figures_B/B06_thickness_vs_time_from_extrema.png` | Thickness-against-time line through the five minima |
| `figures_B/B07_late_window_fringe_tests.png` | Periodogram and late-clear template test |
| `figures_B/B08_late_window_steps.png` | The 1 % late steps against pressure and PID action |
| `figures_B/B09_algorithm_trigger_demo.png` | Rule prototypes and where they trigger |
| `figures_B/B10_algorithm_sensitivity.png` | Trigger time against rule parameters |
| `figures_B/B11_ar_ratio_fringe_fits.png` | Argon-pair thin-film fit (early) and late-clear test |
| `tables_B/oes_trend_0p5s_realnames.csv` | The 0.5 s Trend export with real-wavelength names (B's copy) |
| `tables_B/process_1s_window.csv` | Data-log process columns for the plasma window, 1 s |
| `tables_B/channel_map.csv` | Channel name to wavelength map (B's shorter copy: key, stale name, wavelength, working label; A's has more columns) |
| `tables_B/timeline_B.csv` | Plasma times in B's convention (zero = first ICP light, 11:32:01.5) |
| `tables_B/channel_characterization.csv` | Level, drift, noise and event change for each channel |
| `tables_B/channel_levels_vs_archive_spectra.csv` | Today's window levels against last quarter's spectra |
| `tables_B/corr_raw_raw.csv` | Channel correlation matrix, raw |
| `tables_B/corr_cubic-detrended_smooth.csv` | Correlation matrix, slow part after detrending |
| `tables_B/corr_cubic-detrended_fast.csv` | Correlation matrix, fast part after detrending |
| `tables_B/ratio_metrics.csv` | Drift, noise and event contrast for each channel and ratio |
| `tables_B/fringe_theory.csv` | Predicted reflectance and extrema against oxide thickness, per wavelength |
| `tables_B/fringe_observed_extrema.csv` | Every extremum found by B's final rule |
| `tables_B/fringe_extrema_pred_vs_obs.csv` | Predicted against observed extrema times |
| `tables_B/fringe_fit_summary.csv` | Line through the minima: clear time, rate, starting thickness |
| `tables_B/ar_ratio_early_fit.csv` | Argon-pair thin-film fit before the event |
| `tables_B/ar_ratio_early_fit_robustness.csv` | The same fit over 24 window and drift choices |
| `tables_B/ar_ratio_early_fit_tc_profile.csv` | Fit quality against assumed clear time |
| `tables_B/ar_ratio_late_fit.csv` | Argon-pair fit for a late clear |
| `tables_B/late_clear_template_alpha.csv` | Late-clear fringe template amplitude against assumed clear time |
| `tables_B/late_clear_injection_power.csv` | Detection rate for injected late-clear fringes |
| `tables_B/event_ramp_fits.csv` | B's ramp fit of the event per series (the audit's own version is `tables_C/C_event_ramp_fits.csv`) |
| `tables_B/matched_filter_detections.csv` | Step-filter detections, all series |
| `tables_B/matched_filter_clusters.csv` | Those detections grouped in time |
| `tables_B/matched_filter_per_series.csv` | Strongest detection per series |
| `tables_B/segmentation_changepoints.csv` | Changepoints from piecewise segmentation |
| `tables_B/bocpd_changepoints.csv` | Changepoints from the Bayesian online method |
| `tables_B/cusum_late.csv` | Cumulative-sum test for a change after 4 minutes |
| `tables_B/derivative_extremes.csv` | Largest slopes per series, whole run and late window |
| `tables_B/late_steps.csv` | The two 1 % late steps: size per channel, pressure and PID rate around them |
| `tables_B/algo_defaults.csv` | Trigger times and margins of the rule prototypes at default settings |
| `tables_B/algo_sweep_level.csv` | Level-rule trigger time against threshold |
| `tables_B/algo_sweep_slope.csv` | Slope-rule trigger time against threshold and smoothing |
| `tables_B/algo_sweep_fringe_stop.csv` | Fringe-stop rule against its parameters |
| `tables_B/algo_trigger_summary.csv` | One-line summary of trigger times |
| `tables_B/b01_log.txt` | Printed output of `b01_load_align.py` |
| `tables_B/b04_log.txt` | Printed output of `b04_ratios.py` |
| `tables_B/b05_log.txt` | Printed output of `b05_fringes.py` |
| `tables_B/b05b_log.txt` | Printed output of `b05b_ar_ratio_fringe_fit.py` |
| `tables_B/b06_log.txt` | Printed output of `b06_transitions.py` |
| `tables_B/b07_log.txt` | Printed output of `b07_endpoint_algorithms.py` |

## C: audit

Run: `python -P scripts_C/<name>.py "<raw folder>" "<this folder>"`.

| File | What it is |
|---|---|
| `scripts_C/C_00_common.py` | Loaders, channel map from the CSV header, helpers |
| `scripts_C/C_01_recompute_basics.py` | Hashes, plasma times, one-stream check, noise before and after, raw-channel changes |
| `scripts_C/C_02_event_vs_process.py` | Ramp fits, process variables and detection limits, offset episodes, gas delivered (figure C1) |
| `scripts_C/C_03_minima_null.py` | Own extrema finder, thin-film optics, 1,080-variant sweep, null tests, mixture test (figure C2) |
| `scripts_C/C_04_alternatives.py` | Post-event drift, slow-step search, rate against bias-only phase, F balance, Session 2 predictions (figure C3) |
| `figures_C/C1_event_vs_process.png` | The event against raw channels, ratios, pressure, flows, match positions, RF power and read-out offset episodes |
| `figures_C/C2_minima_null_and_multiverse.png` | The dips and the audit's minima; the lever arm; null probabilities; the 1,080-variant sweep |
| `figures_C/C3_alternatives_quantified.png` | Post-event drift; slow-step limits; rate against bias-only etching; Session 2 predictions |
| `tables_C/C_basics.json` | File hashes, plasma times and durations as recomputed |
| `tables_C/C_noise_quantisation_before_after.csv` | Noise and 1/7-count quantisation per channel, before and after the event |
| `tables_C/C_event_raw_channels.csv` | Change of each raw channel across the event, in counts and percent |
| `tables_C/C_event_ramp_fits.csv` | Ramp start, end and step per series (audit section 3.2 table) |
| `tables_C/C_event_process.json` | Each logged process variable before and after the event, with detection limits |
| `tables_C/C_gauge_offset_episodes.csv` | The 22 read-out offset episodes of the pressure gauge and what they coincide with |
| `tables_C/C_pid_rate_30s_blocks.csv` | Rate at which the PID added CF4, in 30 s blocks |
| `tables_C/C_minima_audit.json` | The audit's minima, fitted line and summary numbers |
| `tables_C/C_minima_multiverse.csv` | All 1,080 analysis variants and their results |
| `tables_C/C_minima_null_probabilities.csv` | Chance of the line hitting the event time and the F20 thickness under each null |
| `tables_C/C_minima_optics_sensitivity.csv` | Fitted rate, clear time and starting thickness against view angle and silicon absorption |
| `tables_C/C_mixture_fit_40_185s.csv` | Test of each blue/UV channel as a mix of argon-like and nitrogen-like time courses |
| `tables_C/C_post_event_slopes.csv` | Drift of each channel and ratio from 240 s to RF off |
| `tables_C/C_late_clear_slow_step_limits.csv` | Largest slow fall found after 5 min and the detection limits |
| `tables_C/C_rate_vs_bias_phase.csv` | ICP-phase rate against how much the bias-only phase etched (the 23 to 47 nm/min table) |
| `tables_C/C_F_balance_ion_flux.csv` | Fluorine demand of oxide and silicon, and ion flux needed, against rate |
| `tables_C/C_session2_predictions.csv` | Oxide left after 120 s of ICP for each story and bias-only time |
| `tables_C/C_alternatives.json` | Summary numbers from `C_04_alternatives.py` |

## Related files outside this folder

| File | What it is |
|---|---|
| `../../lab_sessions/2026-12-02.md` | Lab notebook for the session (revised to the audit) |
| `../../research/LIT_REVIEW_UPDATE_2026-12-02.md` | Literature update written with the audit |
| `../../sop_drafts/SOP_REV6_CHANGE_LOG.md` | SOP corrections found in Session 1 (audit notes added) |
| `../../data/2026-12-02_session1/photos/` | Session photos (several show the login sticker: crop before sharing) |
| `../../../Session 1 12-2-26/` | The three raw files, unchanged |
