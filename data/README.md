# Data

Raw files are as they came off the tool. All times are the tool PC clock.

## session1_2026-12-02_PID_on (pressure controller ON, about 14 min of etch)
- `DATALOG_2026-12-02.csv`: PLASMICON log, 1 s, whole day
- `OES_2026-12-02_S1_RUN1.csv`: OES disk log (two channels were set to 179.8 nm and carry no signal)
- `S1_OES-trend.txt`: OES Trend View export, 0.5 s
- `photos/`, `photos_initial_state/`: tool screens

## session2_2026-12-09_fixed_flow (PID off, 120 s etch, wafer W2)
- `OES_2026-12-09_S2_RUN1.csv`: OES disk log
- `*graphexport.txt`, `rfpowergraph...txt`: PLASMICON graph exports (the data log was not recording). `plasmicongraphexportoes.txt` is partial: use the OES csv
- `2026-12-09_W2_before_map.csv`, `2026-12-09_W2_before_after_map.csv`: nine-point oxide thickness
- `photos/`

## session3_2026-12-17 (the etch run: W2, fixed flow, 5:00 process, oxide cleared)
- `DATALOG_2026-12-17.csv`: PLASMICON log, 1 s, all 12 OES channels
- `OEStrendviewexporttoclipboard.txt`: OES Trend View export, 0.5 s, 11:14 to 11:29 (use this one)
- `OES_2026-12-17_S3_RUN1.csv`: OES disk log
- `OES_..._Snapshot...csv`: full spectrum, 54 s after ignition
- `12_17_26OEStrendexporttxt.txt`: 60 s after the run, dark only
- `W2_after_map_2026-12-17.csv`, `photos/`: after-etch thickness (the 10 nm values look like the F20's lower limit)

The user field in the data log headers is removed; data rows are unchanged.

## session3_2026-12-16 (pump-down only, no etch)
- `DATALOG_2026-12-16.csv`: PLASMICON log covering the pump-down
- `photos/`: data log channel list, recipe, substrate settings
- `photos/pid_config_window_1425.jpg`: PID settings window (Gain 10, Ti 2 s, Td 1 s, Deadband 1.0E-3 Torr, MFC01 and MFC04)

## last_quarter_FALL_2026
Last quarter's OES data. Different recipe and setup. See its README.
