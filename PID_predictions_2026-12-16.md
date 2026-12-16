### Reverse-engineering the PLASMICON PID from Session 1 data

# Objective
Work out the PID controller's structure, gains and units from logged data, and predict the settings window values before checking them in lab.

# Data
- Session 1 (Dec 2), PID on, 830 s window, 1 Hz
- Setpoint 10 mTorr; error = 10 − PRES2 (range 0.5–3.3 mTorr, never < 0)
- CF₄: MFC04, 50 sccm FS, SP 25 | Ar: MFC01, 200 sccm FS, SP 5
- Scripts: `pid_starter.py`, `pid_fit.py`, `pid_predict.py`

# Method
1. Data prep: error and running integral of error (mTorr·min)
2. Least-squares fits of candidate models to both flows, compared by RMS residual and residual plots:
   - I-only: F = F0 + Ki∫e
   - PI: F = F0 + Kp·e + Ki∫e
   - I + offset: F = F0 + Ki∫(e − d)
3. Ki normalized by sccm, full scale, and setpoint to find the output units
4. Converted to standard form (Kc/Ti = Ki) for every unit combination

# Results

| Model      | Gas | Kp      | Ki     | d (mTorr) | RMS (sccm) |
|------------|-----|---------|--------|-----------|------------|
| I-only     | CF₄ | —       | 0.2300 | —         | 0.1048     |
|            | Ar  | —       | 0.0470 | —         | 0.0206     |
| PI         | CF₄ | 0.0036  | 0.2298 | —         | 0.1048     |
|            | Ar  | −0.0099 | 0.0476 | —         | 0.0201     |
| I + offset | CF₄ | —       | 0.3213 | 0.492     | 0.0255     |
|            | Ar  | —       | 0.0632 | 0.443     | 0.0100     |

Units test (CF₄ / Ar ratio): sccm 5.08 | % FS 20.33 | **× setpoint 1.02

# Conclusions
1. Integral-only (Kp ≈ 0)
2. Integrates (e − ~0.47 mTorr); cause unknown: deadband, setpoint, or gauge offset
3. Output = a shared multiplier on the setpoints, ~1.27% per mTorr·min
4. Corrected Ki (CF₄) = 0.32, not 0.23 (~30% low before)
5. The Ar MFC reads ~0.56 sccm high (fixed offset)

# Predictions (made before checking in lab)
- Kc/Ti matches one row of the 8-row table (see `pid_predict.py`)
- Ti ≤ ~0.7 s (0.011 min)
- Td = 0
- Deadband ≈ 0.47 or 0.00047, if it's a deadband
- Kc ≤ Kc max for the matching row (rough bound)

| Setting  | Prediction                                           | Firm or bound?   |
|----------|------------------------------------------------------|------------------|
| Kc       | ≤ Kc max for the matching row                        | Bound (rough)    |
| Ti       | ≤ ~0.7 s (0.011 min)                                 | Bound (firm)     |
| Td       | 0                                                    | Firm             |
| Deadband | ~0.47 (mTorr) or ~0.00047 (Torr), if it's a deadband | Firm if deadband |
| Kc / Ti  | matches one of the 8 rows                            | Firm             |

| Pressure | Output   | Time | Kc/Ti     | Kc max   | Ti max | Deadband |
|----------|----------|------|-----------|----------|--------|----------|
| mTorr    | fraction | min  | 0.01274   | 0.000144 | 0.0113 | 0.468    |
| mTorr    | fraction | s    | 0.0002124 | 0.000144 | 0.678  | 0.468    |
| mTorr    | percent  | min  | 1.274     | 0.0144   | 0.0113 | 0.468    |
| mTorr    | percent  | s    | 0.02124   | 0.0144   | 0.678  | 0.468    |
| Torr     | fraction | min  | 12.74     | 0.144    | 0.0113 | 0.000468 |
| Torr     | fraction | s    | 0.2124    | 0.144    | 0.678  | 0.000468 |
| Torr     | percent  | min  | 1274      | 14.4     | 0.0113 | 0.000468 |
| Torr     | percent  | s    | 21.24     | 14.4     | 0.678  | 0.000468 |

Open questions
- What causes the ~0.47 mTorr offset
- What causes the remaining ±0.05 sccm slow structure in the residuals

Next steps
- Open the PID window in lab and compare to the predictions. Kc/Ti. record whole data table. 

