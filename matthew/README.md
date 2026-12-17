# Matthew

| File | What it is |
|---|---|
| `PID_predictions_2026-12-16.md` | Predicted PID window settings from the Session 1 data |
| `scripts/pid_fit.py` | Controller model fits |
| `scripts/pid_predict.py` | Turns the fit into predicted settings under each unit guess |
| `scripts/pid_starter.py` | Starter script (from the pack): cuts out the PID-on window |
| `output/` | Script outputs |

Run from the repo root: `python matthew/scripts/pid_starter.py`, then `python matthew/scripts/pid_fit.py`.

This folder is yours to change.
