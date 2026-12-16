RIE process control starter pack (FLRIE300-C, MiNDs Lab M138), December 11, 2026

Open 00_START_HERE.pdf first. It explains the tool from the process-control side,
what my two runs showed, and a starter project (section 6).

To run the scripts (Python 3):
    pip install -r scripts/requirements.txt
    python scripts/quicklook.py      Session 1 vs Session 2 pressure and flows
    python scripts/pid_starter.py    data for the starter project
Plots and CSVs land in output/.

data/        raw files from both lab sessions, plus the OES channel name map
scripts/     plasmicon_io.py reads every file format the tool produces
reference/   manuals, SOP Rev 5, Session 1 numbers, figures (look things up here)

Note: plasmicongraphexportoes.txt in data/session2 is partial (4 of 12 traces are
empty); use the OES csv for OES data. All times are the tool PC clock.
