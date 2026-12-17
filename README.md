# RIE process control (Plasmionique FLRIE300-C)

Shared data and work for the RIE in M138.

## Find things

| Looking for | Go to |
|---|---|
| Raw logs from a lab session | [data/](data/README.md) |
| What we have learned so far | [FINDINGS.md](FINDINGS.md) |
| How to add your work | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Matthew's work (PID / pressure control) | [matthew/](matthew/README.md) |
| Toby's work (OES endpoint detection) | [toby/](toby/README.md) |
| Loaders for the tool's file formats | [tools/](tools) |
| Project brief (start here), manuals, SOP Rev 5 | [reference/](reference) |
| Papers, patents and pages we have cited | [reference/sources/](reference/sources/README.md) |

## Run something

```
pip install -r tools/requirements.txt
python tools/quicklook.py
```

`tools/plasmicon_io.py` reads every file format the tool writes.

**This repository is public.** No passwords, no photos showing the login label, no personal details.
