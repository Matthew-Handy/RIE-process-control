# Logging questions resolved: full-spectrum capture and process-parameter logging

Date: 2026-12-01. Tool: Plasmionique FLRIE300-C, PLASMICON + OES Capture (MiNDs M138).
Nothing here has been tried on the tool yet. Every answer comes from the manuals and last quarter's data files; each one has a short in-lab test to settle it.

Paths below are relative to `C:/Users/lingtg/Desktop/NE490 RIE/RIE_OES_SOP_Fall_Archive/` (read-only).
- OES manual = `Lab 3/analysis_generated/OES_Capture_Manual_utf8.txt` (2014 edition)
- RIE manual = `Lab 3/analysis_generated/FLRIE300C_Manual_utf8.txt`
- SOP = Rev 5, `C:/Users/lingtg/Desktop/NE490 RIE/FLRIE300C_SOP_2026 (1).docx` (line numbers refer to its extracted text)

## Short answers

| Question | Answer | Confidence |
|---|---|---|
| A. Continuous full-spectrum capture to disk in OES Capture? | No built-in feature. Only one-at-a-time snapshots and one-at-a-time scope exports. Workable substitutes exist (below). | Medium-high (about 85%) |
| B1. Can PLASMICON log pressure, flows, RF forward/reflected, DC bias to disk? | Yes. It is a documented feature, is on by default at start-up, and writes a CSV to `C:\Users\Public\Documents\FLRIE300-C\Data\`. Which channels are actually in the list on this tool is unverified. | High that the feature exists (about 90%); unknown channel list |
| B2. Can the OES "30 minute rolling buffer" be avoided? | Yes. The limit is 3,600 points in the on-screen Trend graph only. The OES Capture disk log (Channel Log Setup > Enable Logging) is not rolling: last quarter it recorded 54.5 minutes continuously. | High (about 90%), but taking snapshots may stall the disk log (see the RUN_2 risk) |

## Four things in the existing notes that are wrong or unproven

1. **The spectrometer is almost certainly ASEQ, not Ocean Optics.** OES manual §1.1: the software "can control any USB spectrometer from ASEQ Instruments"; §2.3 calls it a HID device needing no driver. Snapshot files have 3,648 pixels, matching the ASEQ LR1 (Toshiba TCD1304, 3,648 px, USB HID) on ASEQ's product page. The SOP equipment list (lines 98 and 101 of the extracted text) says "Ocean Optics". The RIE manual never names the spectrometer maker. OceanView / SpectraSuite documentation therefore most likely does not apply. An Ocean Optics USB4000 also has 3,648 pixels, so test A step 1 confirms the model.
2. **"30 minutes" is not a time limit.** OES manual §6.2: the Trend graph "is capable of storing the last 3600 data points for each channel". 3,600 points is 12 minutes at the 0.2 s cadence both archived trend exports used (`Wafer_1_data/backside_trend.txt`, `Lab 3/.../OES_FRONT_OES_TREND.csv`, 3,600 and 3,599 rows, each spanning 12.0 min). It is 30 minutes only at 0.5 s per point.
3. **The OES disk CSV is not rolling.** SOP §5.9 says "the OES logging CSV only stores 30 minutes". `Wafer_1_data/RUN_1.csv` is a real OES Capture channel log (first column "Timestamp [Days]", as OES manual §5.3 describes). It holds one unbroken segment from 15:01:26 to 15:55:56 on 2026-09-14: 4,087 rows, 54.5 minutes, steady 0.80 s cadence. It also contains rows from 2026-09-10, so the file appends across sessions and days. CLAUDE.md line 20 should be corrected to match.
4. **No PLASMICON process-parameter log exists in the archive.** The two files labelled as PLASMICON logs (`Lab 3/.../OES_FRONT_MAIN_PROG_ETCH_LOG.csv`, `Wafer_1_data/backside etch trend log.txt`) are right-click exports of the PLASMICON OES graph: tab-separated "Time - OES Channel CHn / Counts" pairs for CH1-CH4 only, HH:MM:SS times, each exactly one hour (about 7,200 rows at 0.5 s). The true DATALOG is CSV with an ISO 8601 first column (RIE manual §7.9). None is in the archive, so its columns and sample rate are unknown. The filename `DATALOG_YYYY-MM-DD.csv` in the archive's planning notes is a guess, not from the manual.

---

## Question A: continuous full-spectrum capture

### What the documents say
- OES manual §1.3: "Snapshots of the spectrum can be saved to disk... Channels can be continuously logged to disk." Continuous logging is stated for channels only.
- OES manual §7.2 lists every way to capture spectral data: Take Snapshot + Save Snapshot (CSV), right-click > Export Data to Excel, right-click > Export Data to Clipboard, Export Simplified Image, Print Window. None is automatic or repeating.
- OES manual §6.1.1: at most 5 snapshots are held at once. Each saved file carries a millisecond timestamp, exposure time and scan count in its header (confirmed in `Lab 3/.../Wafer2_end.csv`).
- OES manual §5.4 and RIE manual §7.8: the TCP server streams channel data only, not spectra.
- OES manual §1.2 and §3.1: a running OES Capture session reserves the spectrometer.
- SOP §5.9, Scope View: "This full spectrum data is not logged and only the most recent scan will be displayed and available for snapshot."
- `Wafer_1_data/Mid Backside Run_3.txt`: a scope-view export. One export contains the live spectrum plus every loaded snapshot as column pairs, 3,648 rows. So Export Data to Clipboard gives a full spectrum in two clicks, with no naming dialog.

### Best-supported answer
No native continuous full-spectrum logging. The 15% doubt is because the manual is dated 2014 and the installed version is reported as v1.1.1; a newer build could have a menu item the manual lacks. The test below closes that gap.

Third-party capture software is a poor route. Spectragryph lists ASEQ devices and has a loop mode with on-the-fly saving, and ASEQ ships its own application plus LabVIEW and VC++ examples. But only one program can hold the spectrometer, so OES Capture would have to be closed. That stops the TCP stream, PLASMICON loses CH1-CH10 and raises the OES COMM alarm (RIE manual §7.10), and endpoint recipes cannot run. It also means installing software on the tool PC. I did not verify licensing or that either program works with this unit. Keep it as a last resort for a dedicated characterization session. If step 1 of the test shows an Ocean Optics model after all, OceanView's scheduled graph saving (Configure graph saving > File Writer) is the equivalent last resort, with the same cost of closing OES Capture.

### 10-minute test (no plasma, no gas; do it during pump-down)
1. In OES Capture, read the **Device** field in the status bar at the bottom (model and serial number), then **Help > About** (version). Write both down. "LR1" or "ASEQ" confirms correction 1.
2. Click **Start Scan** (toolbar), then **Scope View**. A dark, noisy flat spectrum is fine.
3. Open each menu (**File, Edit, View, Help**) and note any item not in this list: Print Window, Export Simplified Image, Exit; Scan Setup, Channel Log Setup, Wavelength Calibration, TCP Server Setup; Show Analysis Options, Show Scope/Trend/Table View. Open **Edit > Scan Setup** and **Edit > Channel Log Setup** and look for any "save spectrum", "log spectrum" or "auto snapshot" checkbox. Press Cancel, not OK.
4. Right-click the spectrum graph and note every item in the menu.
5. Time the snapshot route: click **Take Snapshot**, type a name, OK, click **Save Snapshot**, choose a folder, save. Do three and note seconds per snapshot.
6. Time the clipboard route: right-click graph > **Export Data to Clipboard**, switch to Notepad, Ctrl+V, Ctrl+S with a time-of-day filename. Do three.
7. Take a 6th snapshot without removing any, to see what the 5-snapshot limit does.

What the result means:
- An extra menu item or checkbox for spectrum logging: continuous capture exists. Turn it on for 2 minutes and check the file grows.
- Nothing extra (expected): continuous capture is not available. Use the cadence you measured in steps 5 and 6 to plan sampling. Expect roughly 30-45 s per snapshot and 5-10 s per clipboard export.

### Fallbacks (ranked; none depends on the test result)
Caution for all of these: last quarter the OES disk log slowed down right after a snapshot was taken (see the RUN_2 risk under Question B). Until Part 3 step 10 of test B clears it, assume snapshots and exports can thin out the disk log, and keep the PLASMICON log running as the trend record.
1. **Timed manual snapshots.** Use the PLASMICON stopwatch or a phone timer. Take one at plasma-on plus 30 s, then every 2 minutes, plus one just before plasma-off. Take first, save later: Take Snapshot captures the moment, and up to 5 wait in the list. Save and Remove in batches of 4 during quiet stretches. File headers carry exact timestamps.
2. **Clipboard exports.** Faster than snapshots. Remove loaded snapshots first so each export is the live spectrum only. The export has no timestamp, so put the clock time in the filename.
3. **Clipboard watcher (optional, cuts step 2 to two clicks).** A PowerShell window on the tool PC saves each new export automatically. It needs PowerShell 5 or later (Windows 10) and permission to run a script on the tool PC. It only reads the clipboard and writes text files.
   ```powershell
   $dir = "C:\Users\Public\Documents\OES_spectra\$(Get-Date -f yyyyMMdd)"
   New-Item -ItemType Directory -Force $dir | Out-Null
   $last = ""
   while ($true) {
     $c = Get-Clipboard -Raw
     if ($c -and $c -ne $last -and $c -match "Wavelength") {
       $c | Out-File "$dir\spec_$(Get-Date -f HHmmss).txt" -Encoding utf8
       $last = $c; [console]::Beep()
     }
     Start-Sleep -Milliseconds 500
   }
   ```
   Untested. Try it in the no-plasma test first; a beep means a file was written.
4. **Many-channel disk log as a coarse spectrum.** Add extra channels at lines of interest (Edit > Channel Log Setup) and let the disk log record them continuously. Lab 3 ran 12 channels in OES Capture while PLASMICON kept receiving CH1-CH4, so more than 10 is possible. Risk: SOP §5.7 and §5.9 say channel-name changes can crash PLASMICON graphing. Only append new rows below the existing ten, never rename or reorder CH1-CH10, do it with no recipe running, then confirm the PLASMICON OES graph still opens before going further. The maximum channel count is unknown.

---

## Question B: logging process parameters, and avoiding the OES buffer limit

### What the documents say
- RIE manual §7.9 (p. 42-44), Graphs & Logging page: "for displaying the historical trend of a selection of data channels including pressure, RF power, and gas flow, as well as for configuring the data logger that logs these parameters to disk."
  - Data Log Configuration panel: **Start/Stop** button, **Log Rate** (points per minute, maximum 600, which is 10 per second), **Log File** (click the name to set a new one).
  - "logging is enabled automatically on start-up and the data is sent to a default log file located in: C:\Users\Public\Documents\FLRIE300-C\Data\". CSV; first column local time in ISO 8601.
  - **Data Log Config** button: Default Log Rate, Default Data Log Directory, New Channel, Delete Channel, and per channel a Channel Name (header text), **CVT Tag** (the system parameter to record) and Format String.
- RIE manual §7.3, Table 12: only the **Administrator** level has "Modify Logging" and "Modify Graphs". Power User and User can run recipes but cannot change the channel list. The manual gives the default Administrator account in §7.2.
- RIE manual §7.5: the RF panels show forward power, reflected power and **DC Bias** in volts, so those values exist in the software. The manual has no printed list of CVT tag names; they must be read from the tag picker on the tool.
- RIE manual §7.9, Graph Editor: each plot has **Sample Period**, **History Length** and **Buffer Size** ("number of data points to keep in memory"). The graphs are therefore rolling buffers too; the archived OES graph exports hold one hour. Pressing OK in the Graph Editor "will cause the Graph Page to reset, clearing the plot history for all graphs."
- RIE manual §7.8: OES channels named CH1-CH10 are available to PLASMICON, and the intensity "can be logged into csv files" there.
- SOP "Navigating Graphing Screen" (referred to as 5.7): "Log Record Toggle: Sets whether graphed information is written to the log file." This disagrees with the manual: the logged channels come from the Data Log Config list, not from what is graphed. Trust the manual until the test shows otherwise.
- OES manual §5.3 and §7.3: Channel Log Setup has **Log Interval** (minimum time between rows), **Enable Logging**, **Log File**.

### Best-supported answer
- The PLASMICON data logger is the intended process record and has probably been writing files all along, including for last quarter's runs. Whether pressure, MFC flows, both RF forward/reflected pairs and DC bias are in its channel list is the one open point. If any are missing, an Administrator adds them with New Channel and the matching CVT tag.
- For OES trends, record on disk in two places: OES Capture's own channel log and CH1-CH10 in the PLASMICON data log. Treat the on-screen Trend graph as a display only.
- Known risk: in `Wafer_1_data/RUN_2.csv` the row spacing starts at 0.8 s, then grows from 1.2 s to 6 s between 16:37:32 and 16:39:46, recovers to 0.8 s by about 16:41, and from about 16:50 grows steadily to 10-25 s by 17:09. The Trend graph kept 0.2 s data throughout. The first slowdown begins 7 s after the snapshot `Mid Backside Run.csv` was taken (header timestamp 16:37:25.5). So taking or holding snapshots, or the dialogs they open, probably stalls the disk log. This is a correlation from one file, not a proven cause. RUN_1.csv, an hour earlier, shows no slowdown over 54 minutes. This is why the redundant PLASMICON log and the checks in Part 3 matter.

### 10-minute test (no plasma, no gas; do it during pump-down)
Part 1, read-only, any login:
1. Open File Explorer at `C:\Users\Public\Documents\FLRIE300-C\Data\`. Sort by Date modified. Note the file names, and whether there are files dated 2026-09-14 and 2026-09-17 (last quarter's runs; copy those out too).
2. Press F5 twice, 30 s apart. The newest file's size should grow. Growing means logging is running now.
3. Copy the newest file to a USB stick or the Desktop, and open the **copy** in Notepad (never the live file; Excel can lock it). Photograph or write down the header row. Check the first column is ISO time, and work out the row spacing from two adjacent timestamps.
4. In PLASMICON tap **Graphs**. In the Data Log Configuration panel note the Start/Stop state, Log Rate and Log File name. Tap each graph selector (Pressure, RF Power, Gas Flow, OES) and confirm the traces move.

Part 2, needs an Administrator-level login:
5. Tap **Data Log Config**. Photograph the Data Logging Channels list. Double-click one row to see its CVT Tag and Format String, then Cancel.
6. If anything is missing, tap **New Channel**, pick the tag, and give it a plain name. Wanted: chamber pressure, each MFC actual flow, RF1 forward and reflected, RF2 forward and reflected, DC bias, CH1-CH10. Photograph the tag picker list for the record. Leave Graph Page Setup alone, since OK there clears all graph history.
7. Write down the current Log Rate and Log File name first. Set Log Rate to 60 or 120 per minute (1 or 2 per second), click the Log File name and enter a test name, and let it run 2 minutes. Copy the file out and check the new columns hold sensible numbers (pressure near base, flows 0, powers 0). Then put the Log Rate and Log File back as they were, since the tool is shared.

Part 3, OES disk log (any login):
8. In OES Capture: **Edit > Channel Log Setup**. Do not touch the channel names. Set Log Interval (0.5 s is reasonable), set Log File to a new name such as `OES_2026-12-xx_test.csv`, tick **Enable Logging**, OK. Click **Start Scan**.
9. After 3 minutes, copy the file out and open the copy. The first column is in days: spacing in seconds = (t2 - t1) x 86400. Rows should be evenly spaced at or just above the Log Interval.
10. Snapshot interference check: with logging still on, go to Scope View, take two snapshots (Take Snapshot, name, OK) and do one right-click > Export Data to Clipboard. Note the clock time of each. Leave the snapshots in the list.
11. Leave the log running for the rest of the pump-down (30 minutes or more; the RUN_2 slowdown took 13 minutes to appear). Then copy the file and check the spacing at the start, around the step 10 times, and at the end. Afterwards Remove the snapshots and check whether spacing recovers.

What the result means:
- Step 3 header already has pressure, flows, RF and DC bias: nothing to configure. Just copy the file after every run.
- Header lacks some: step 6 fixes it. If no Administrator login is available to you, use fallback 1 below.
- Folder empty or file not growing: press Start in the Data Log Configuration panel and recheck. Also read Default Data Log Directory in Data Log Config, since the folder may have been moved.
- Steps 9-11 spacing stays even: the OES disk log is reliable and snapshots are safe to take during a run.
- Spacing grows after the step 10 times: snapshots or exports stall the disk log. During runs, make the PLASMICON log the trend record, take few snapshots, and remove each from the list straight after saving.
- Spacing grows with no snapshot activity: the disk log degrades by itself. Rely on the PLASMICON log, and restart OES Capture before each real run.

### Per-run routine once the test passes
1. Before plasma: new OES log file name for this run (the file appends otherwise), Enable Logging ticked, Start Scan. In PLASMICON, new Log File name and Start.
2. Two minutes in: check both files are growing in File Explorer.
3. After the run: copy both files plus snapshots to a dated folder before closing either program.
4. Afterwards, check row spacing in both files from the timestamps.

### Fallbacks that do not depend on the answer
1. **Export each PLASMICON graph before its buffer wraps.** On Pressure, RF Power, Gas Flow and OES graphs in turn: right-click (tap and hold) > **Export Data to Clipboard** (or Export Data to Excel), paste into Notepad, save. Needs no Administrator rights. The OES graph held one hour last quarter; the other graphs' buffers are unknown, so export every 20 minutes and at the end of the run until measured. Use Zoom to Fit first. DC bias may not be on any graph, and adding a plot needs Administrator rights; use fallback 4 for it.
2. **Export the OES Capture Trend graph every 10 minutes** the same way (right-click > Export Data to Clipboard). At 0.2 s per point the graph holds 12 minutes, so 10-minute exports overlap.
3. **Stretch the Trend buffer.** It holds 3,600 points, so slower points mean a longer window: in Scan Setup, Number of Scans = 5 at 100 ms exposure should give roughly 0.5 s per point (30 min), 10 roughly 1 s (60 min). These are estimates; measure the spacing from an export. This costs time resolution and changes what PLASMICON sees, so avoid it on endpoint runs.
4. **Manual readings.** For a short run, photograph the RF panel (forward, reflected, DC bias) and the pressure and flow readouts once a minute. Phone photos carry timestamps.
5. **Scripted copies.** A scheduled `robocopy` of the Data folder and the OES log folder to a USB stick every few minutes protects against a crash losing the file. Needs permission to run on the tool PC.

---

## Suggested edits for SOP Rev 6 and CLAUDE.md
- SOP equipment list: spectrometer is ASEQ Instruments (confirm model from the status bar), not Ocean Optics.
- SOP §5.9: Trend View holds 3,600 points (12 min at 0.2 s), not 30 minutes. The Channel Log Setup CSV is continuous and appends; use a new file name per run.
- SOP §5.7: logged channels are set in Data Log Config (Administrator only), independent of what is graphed; default folder `C:\Users\Public\Documents\FLRIE300-C\Data\`; maximum 600 samples/min. Graphs are rolling buffers.
- CLAUDE.md line 20: replace with "OES Trend graph is rolling (3,600 points); the OES disk channel log and PLASMICON data log are continuous. Full-spectrum = snapshots or scope exports only."

## Web sources
- [ASEQ Instruments LR1 product page](https://www.aseq-instruments.com/LR1.html): TCD1304, 3,648 pixels, USB HID, 64-spectrum onboard memory, LabVIEW and VC++ examples.
- [Spectragryph acquisition help](https://effemm2.de/spectragryph/about_help_manual_acquire.html): lists ASEQ among supported devices; loop mode and on-the-fly saving. Licensing not checked.
- [OceanView saving, Ocean Optics tech tip](https://www.oceanoptics.com/?p=545): Configure graph saving adds a File Writer. Only relevant if the spectrometer turns out to be Ocean Optics.
