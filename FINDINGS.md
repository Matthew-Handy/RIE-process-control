# Findings log

| Date | Who | Result | How checked | Status |
|---|---|---|---|---|
| 2026-12-09 | Toby | W2 oxide removed 91.3 nm in 120 s (45.6 nm/min), fixed flow | Nine-point F20 map before and after; `toby/analysis/2026-12-09_session2/` | One run |
| 2026-12-09 | Toby | No step in OES channels during those 120 s; film not cleared | OES disk log | One run |
| 2026-12-02 | Toby | OES event 188-226 s after ICP on; may be the oxide clearing | `toby/analysis/2026-12-02_session1/` | Not validated |
| 2026-12-16 | Matthew | Predicted PID window settings from Session 1 logs, before lab | `matthew/PID_predictions_2026-12-16.md`, `matthew/scripts/pid_fit.py` | Settings window photographed Dec 16 |
| 2026-12-17 | Toby | W2 oxide cleared about 100-133 s after plasma on; 703.4 nm down about 25 %, 387.2 nm up about 60 %; no later change to 300 s | Sheet rule written beforehand passed at 118 s; `toby/analysis/2026-12-17_session3/` | Established for this run |
| 2026-12-17 | Toby | The Dec 2 optical change was the oxide clearing; about 39-45 nm/min for this recipe | Two thicknesses cleared, one run without clear showed no change | Likely |
| 2026-12-17 | Toby | 387.2 / 703.4 ratio as an endpoint signal | Tuned on the same three runs | Candidate, not validated |
| 2026-12-17 | Toby | Mechanical-pump stage slower on Dec 16 than Dec 2; cause unknown | Data logs; gauge is unreliable near 1 mTorr | Observation |
