# Literature review update after Session 1 (2026-12-02)

This file adds to `LITERATURE_REVIEW.md` (2026-12-01), which is kept unchanged. Where the two disagree, this file is the newer one and says why. It was written together with the audit `../analysis/2026-12-02_session1/C_AUDIT_AND_NEXT_STEPS.md`; "audit" below means that file.

Plain-language summary first, sources after.

## 0. How much to trust this update

Same labels as the old review:

| Label | Meaning |
|---|---|
| read | The document's text was fetched and the relevant pages were read |
| abstract | Only the publisher's or repository's abstract page was read |
| snippet | Only a search-result excerpt was seen |
| fetched, summarised | The page was fetched and summarised by a helper model; not read line by line |
| recall | From memory; not looked up or not verifiable today |
| my calc | Arithmetic done for this project |

About 65 web searches and fetches were made on 2026-12-02. **Most of the classic papers on this exact question are behind paywalls and could not be opened**: Mogab 1977 (full text), Marcoux and Foo 1981, Roland 1985, Litvak 1996, Gottscho and Donnelly 1984, the Coburn and Winters reviews, the Oehrlein-group ICP papers, and the standard molecular band tables. What is attributed to them below is abstract, snippet or recall, and is marked. Nothing here was measured on our tool except where it says "Session 1".

Confidence words: **high** = a primary source was read and says it directly; **medium** = abstract-level or several weaker sources agree; **low** = snippet, recall or my own inference.

## 1. What changes, in seven lines

1. **Old review, section 3.1: "the fluorine that was being used up rises slightly" at oxide clear. Withdrawn.** No source says it. In plain CF4, exposed silicon takes more fluorine than oxide does, so fluorine should **fall or stay flat**. Confidence in the direction: medium. Confidence in any size: low.
2. **A fluorine drop of about 20 % at clear is possible, not documented.** Rough arithmetic says 10 to 21 % for a 100 mm wafer etching at 44 nm/min, and 3.5 to 7 % at 15 nm/min.
3. **Fringes in OES lines are real physics, but the only published size is 2 % or less**, in a side-viewing capacitive tool, and the same paper saw none on an inductive tool viewed from the side. Looking straight down at the wafer is the geometry where the effect is used on purpose. No published number supports the 7 to 14 % dips of Session 1. They are allowed, not expected.
4. **39 to 47 nm/min is inside the published range for CF4 oxide etching, toward the high end for 100 W plus 20 W.** So is 7 to 21 nm/min. The literature cannot choose.
5. **The 297.7 nm "CO" channel is probably not a clean CO channel** when nitrogen is present (a nitrogen band sits there [recall]). Nitrogen bands may also sit under the 656, 685 and 703 nm windows [recall].
6. **CN at 387 nm rising by two thirds at an oxide clear is not in any source.** CN needs carbon and nitrogen; it is used as an air-leak and nitride marker. A rise fits "an oxygen source went away", which does not say which source.
7. **A similar small ICP could not run CF4 repeatably below 50 W bias and 15 mTorr.** Our recipe is in that corner. Plan for scatter between runs.

## 2. Sources added today

| # | Source | Link | How checked | Confidence |
|---|---|---|---|---|
| S1 | Samara, de Marneffe, el Otell, Economou, "In-situ monitoring of etch uniformity using plasma emission interferometry", J. Vac. Sci. Technol. B 33, 031206 (2015) | https://www.chee.uh.edu/sites/chbe/files/faculty/node/situ-monitoring-etch-uniformity.pdf | read (whole letter) | high |
| S2 | Mackenzie, Johnson, Johnson, Martinez (Plasma-Therm), "Real-Time Plasma Deposition Thickness Control using In Situ Optical Emission Interferometry", AVS 2012, PS1-TuM4 | https://www2.avs.org/symposium2012/Papers/Paper_PS1-TuM4.html | abstract | high for what the abstract says |
| S3 | Goodlin, Boning, Sawin, "Quantitative analysis and comparison of endpoint detection based on multiple wavelength analysis", ECS 2002 | https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/ECS02-Endpoint-Goodlin.pdf | read (introduction and experiment) | high |
| S4 | L. Fuller, "Plasma Etching" lecture notes, RIT, 2013 | https://people.rit.edu/lffeee/Plasma_Etch.pdf | read (pp. 17-20, 53-60) | medium (teaching notes) |
| S5 | Utah Nanofab, "Oxford 100 Material Etch Rates", 2011 | https://www.nanofab.utah.edu/wp-content/uploads/2022/10/Oxford-100-Material-Etch-Rates-Aug-2011.pdf | read (whole sheet) | high (measured table) |
| S6 | A. B. M. K. Alam, "Etching Process Development of SiO2 Etching Using Inductively Coupled Plasma", MSc thesis, Univ. of Eastern Finland, 2015 | https://erepo.uef.fi/server/api/core/bitstreams/dbf96830-3f8f-40cf-b06c-d0da2149bd80/content | read (sections 3.2, 4.0-4.2) | medium-high |
| S7 | Lim, Choi, Efremov, Kwon, "Dry Etching Performance and Gas-Phase Parameters of C6F12O + Ar Plasma in Comparison with CF4 + Ar", Materials 14 (2021) | https://pmc.ncbi.nlm.nih.gov/articles/PMC8037253 | fetched, summarised | medium |
| S8 | UCSB Nanofab wiki, ICP etch recipes and SiO2 test data | https://wiki.nanofab.ucsb.edu/wiki/ICP_Etching_Recipes | snippet | medium |
| S9 | Zhang and Watson, "Reactive Ion Etching Selectivity of Si/SiO2: Comparing of two fluorocarbon gases CHF3 and CF4", Penn protocol, 2019 | https://repository.upenn.edu/scn_protocols/55 | snippet (conditions not seen) | low-medium |
| S10 | Sobolewski, "Origin of electrical signals for plasma etching endpoint detection", Appl. Phys. Lett. 99 (2011) | https://www.nist.gov/node/1197086 | abstract | high for the abstract |
| S11 | Sobolewski and Lahr, J. Vac. Sci. Technol. A 30 (2012) | https://www.nist.gov/node/1197081 | abstract | high for the abstract |
| S12 | d'Agostino, Cramarossa, De Benedictis, Ferraro, "Spectroscopic diagnostics of CF4-O2 plasmas during Si and SiO2 etching processes", J. Appl. Phys. 52, 1259 (1981) | https://www.osti.gov/biblio/6563638 | abstract | high for the abstract |
| S13 | Mogab, "The loading effect in plasma etching", J. Electrochem. Soc. 124, 1262 (1977) | https://www.bohrium.com/paper-details/the-loading-effect-in-plasma-etching/812079939661594626-4308 | snippet of abstract | medium |
| S14 | "Silicon etching mechanism and anisotropy in CF4+O2 plasma", J. Appl. Phys. 54, 5966 (1983) | https://researcher.watson.ibm.com/publications/silicon-etching-mechanism-and-anisotropy-in-cflessinfgreater4lessinfgreaterolessinfgreater2lessinfgreater-plasma | snippet of abstract | medium |
| S15 | Booth, Cunge, Chabert, Sadeghi, "CFx radical production and loss in a CF4 reactive ion etching plasma: fluorine rich conditions", J. Appl. Phys. 85, 3097 (1999) | https://www.researchgate.net/figure/Atomic-fluorine-density-profiles-determined-using-actinometry-with-the-7504-nm-emission_fig3_230960664 | snippet only | medium-low |
| S16 | Steinbruchel and Curtis, "The role of F atoms in the reactive sputter etching of silicon dioxide", MRS Proc. 76, 179 (1986) | https://www.cambridge.org/core/journals/mrs-online-proceedings-library-archive/article/role-of-f-atoms-in-the-reactive-sputter-etching-of-silicon-dioxide-langmuir-probe-and-optical-actinometry-measurements/5DA1CEC3BE6D8F2AC81436B68FEAEFFF | abstract | high for the abstract |
| S17 | Chabert, Lichtenberg, Lieberman and co-workers, instabilities in electronegative inductive discharges (AVS 2001 PS2-WeM3; J. Vac. Sci. Technol. A 21, 2003) | https://www2.avs.org/symposium2001/Papers/Paper_PS2-WeM3.html | abstract and snippet | medium |
| S18 | O'Neill and Singh, "Role of the chamber wall in low-pressure high-density etching plasmas", J. Appl. Phys. 77, 497 (1995) | https://researcher.ibm.com/publications/role-of-the-chamber-wall-in-low-pressure-high-density-etching-plasmas | snippet of abstract | medium |
| S19 | Schaepkens, Bosch, Standaert, Oehrlein, "Influence of reactor wall conditions on etch processes in inductively coupled fluorocarbon plasmas", J. Vac. Sci. Technol. A 16, 2099 (1998) | https://research.tue.nl/en/publications/4facaf2e-16d0-4293-811e-fc7c7b395b28 | snippet of abstract | medium |
| S20 | US7456939 (CN emission as an air-leak indicator) | https://patents.google.com/patent/US7456939 | snippet | medium |
| S21 | US6982175, US5980767 (SiF near 440 nm in silicon and oxide etch endpoints) | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6982175 | snippet | medium |
| S22 | US6969619 (endpoint algorithm) | https://patents.google.com/patent/US6969619 | fetched, summarised (first 60 % of the text) | medium |
| S23 | Filmetrics / KLA F20 datasheet; Univ. of Wisconsin F20 page | https://kla.com/wp-content/uploads/Filmetrics_Datasheet_-_F20_Q8n.pdf ; https://wcnt.wisc.edu/nanofabrication/metrology/filmetrics-f-20-optical-reflectometer/ | snippet | medium |
| S24 | Oxford Instruments blog, "Automatic endpoint detection", 2020 | https://plasma.oxinst.com/blog/2020/automatic-endpoint-detection | fetched, summarised | medium |
| S25 | IBM, "Observations of argon emission lines used for fluorine atom actinometry in low power rf discharges" | https://research.ibm.com/publications/observations-of-argon-emission-lines-used-for-fluorine-atom-actinometry-in-low-power-rf-discharges | snippet | medium-low |
| S26 | MRS Proc. 569, 89, "In-situ spectroscopic ellipsometry and optical emission studies of CF4/O2 plasma etching of silicon nitride" | https://link.springer.com/article/10.1557/PROC-569-89 | snippet | low-medium |
| S27 | Mogab, Adams, Flamm, "Plasma etching of Si and SiO2: the effect of oxygen additions to CF4 plasmas", J. Appl. Phys. 49, 3796 (1978) | https://www.osti.gov/biblio/6927381 | snippet of abstract | medium |
| S28 | Plasma-jet study reporting CN violet overlapped with N2+ first negative and N2 second positive between 380 and 400 nm, Plasma Chem. Plasma Process. (2017) | https://link.springer.com/10.1007/s11090-017-9867-x | snippet | medium |
| S29 | N2 band tables: Lofthus and Krupenie, J. Phys. Chem. Ref. Data 6 (1977) | https://srd.nist.gov/jpcrdreprint/1.555546.pdf | located, not opened | band positions quoted below are recall |

## 3. Findings by topic

### 3.1 Fluorine at the oxide-to-silicon clear

What the sources say:

- Silicon etching uses up atomic fluorine and lowers its density in the gas ("loading"). Mogab 1977 built the loading model on this (S13). In CF4/O2 the silicon loading effect "leads to a substantial decrease" of fluorine measured by F/Ar actinometry (S14). In a capacitive CF4 plasma the fluorine density was about 50 % lower with a silicon wafer on the electrode than with a metal one (S15; the number was seen only in a search excerpt). In CF4/O2, F and O emission are lower while silicon or nitride is etching (S26).
- The textbook endpoint case is the mirror image: at the end of a silicon or polysilicon etch the F 704 nm line **recovers** (S4).
- In selective, polymer-forming chemistries (CHF3-type), fluorine lines "changed little" at oxide clear (US5290383, already in the old review). There the silicon is protected and hardly etches, so no new fluorine sink appears.
- Oxygen added to CF4 raises atomic fluorine, up to about 23 % O2 in one classic study (S27). Etching oxide releases oxygen; when the oxide is gone that small oxygen supply stops. This pushes fluorine down at clear as well [inferred].
- Whether oxide etching is limited by fluorine or by ions depends on conditions (S16; S7 found a fluorine-limited regime in a CF4/Ar ICP at 200 W bias).

What follows for us:

- **Direction.** In plain CF4/Ar, expect fluorine to fall or stay flat when silicon is exposed. It should not rise. Confidence medium: the direction rests on loading studies and silicon-etch endpoints, and no opened source shows an F/Ar trace across an oxide-on-silicon clear in CF4/Ar.
- **Size** [my calc; audit section 3.6]. Per nm removed, silicon takes 2.3 times the fluorine that oxide takes. For a 100 mm wafer the extra fluorine demand at clear is 1.4 sccm of F atoms at 44 nm/min and 0.5 sccm at 15 nm/min. If the plasma frees 7 to 14 sccm of F atoms (a guess at 100 to 200 eV per atom from 100 W), the drop is 10 to 21 % or 3.5 to 7 %. Confidence low.
- **A consistency test from the literature:** if silicon caused the drop, fluorine stays low for as long as silicon is exposed, and SiF does not fall.

Session 1 against this: the "F" windows fell 20 to 25 % in 34 to 38 s and stayed low. That agrees in direction, and in size only for a fast etch. Caveat: the windows are not confirmed to be fluorine.

### 3.2 The other standard endpoint species

| Species (nm) | Expected at oxide clear | Source | Session 1 |
|---|---|---|---|
| CO 483.5 (also 451, 519.8, 297.7) | Falls (product of oxide) | S4, old review | 483.5 not monitored. 297.7 did not fall (+0.5 to +4.5 %). See 3.3. |
| O 777 | Falls | S3 lists it; direction from recall | Not monitored |
| SiF about 440 (436.8, 440.1, 443.0) | Falls in selective chemistry when the etch ends (S21). In non-selective CF4 that goes on etching silicon it should not fall; a small rise is plausible [inferred] | S21, S3 | 439.4 rose 7 to 10 %. Consistent, but the window may be an argon ion line or a nitrogen band. |
| F 703.7, 685.6 | Falls or flat (3.1) | S13, S14, S4 | Fell 20 to 25 % |
| CN 387, N2 337 | Used for nitride endpoints and leak detection, not for oxide on silicon | S20, S4 | 387.2 rose 61 to 67 %; 336.9 rose 9 %. Not predicted by any source. |
| Electrical signals | In a CF4/Ar ICP with rf bias, at an oxide-on-silicon endpoint the bias impedance, ion current and electron energies all change (S10, S11) | abstracts | DC bias not logged. The matching network was active from 141 to 252 s (audit 3.3). |

S10 and S11 matter for one more reason: they show that a blanket oxide clear in a CF4/Ar ICP changes the whole plasma, not one line. The old review's "a few percent at best" for the chemistry step was too cautious for a full blanket wafer. No source gives a size.

### 3.3 What may sit in each OES window

The band tables could not be opened (S29), so individual band positions are from memory and need a saved spectrum to confirm.

| Window (nm) | Intended | Other candidates | Basis |
|---|---|---|---|
| 297.7 | CO | N2 second positive band near 297.7 nm [recall] | The N2 second positive system spans about 275 to 498 nm (snippet). With 336.9 nm as bright as argon in Session 1, assume this window is partly nitrogen. |
| 336.9 | N2 337.1 | NH 336.0 if hydrogen is present [recall] | Standard |
| 387.2 | CN 388.3 | N2+ first negative bands near 388 to 391 nm [recall]; these are reported overlapped with CN between 380 and 400 nm (S28) | So a rise here may be CN or ionised nitrogen |
| 420.0 | Ar 419.8 / 420.1 | N2 band near 420 nm [recall] | Old review already flagged this |
| 439.4 | SiF | Ar ion line near 440 nm; N2 bands near 434 and 442 nm [recall] | Undecided |
| 656.5, 685.3, 703.4 | H, F, F | N2 first positive bands cover roughly 580 to 750 nm [recall] | In Session 1, 656.5 and 685.3 nm kept decaying after the event the way 336.9 nm did, which fits a nitrogen-like background under them [audit 3.7] |
| 706.9 | Ar 706.7 | Partly fed from long-lived argon states [recall]; other argon lines behave differently from 750.4 at low power (S25) | Keep 750.6 as the reference |
| 750.6 | Ar 750.4 | none important | Standard actinometry line |

Consequence: **in a nitrogen-rich plasma, none of the chemistry windows is clean.** The first job of saved spectra is to see whether the F lines stand above the background at all.

### 3.4 Thin-film interference in OES signals

- **Documented, small.** Ordinary OES line intensities oscillated while 600 nm of oxide and 2,000 nm of resist were etched on 300 mm wafers in a capacitive tool viewed through a side window. The period scaled with wavelength, which is how the authors ruled out plasma instability. **Peak-to-peak size: up to 2 % of the mean.** Non-uniform etching washed the fringes out (S1, read).
- **Not seen on an inductive tool from the side.** The same paper reports no pattern in a transformer-coupled reactor with the wafer 10 cm from the quartz window (S1).
- **Used on purpose from above.** Plasma-Therm views plasma light reflected from the substrate through a hole in the top electrode and counts cycles and fractions of cycles; for films under about 100 nm, where no full cycle occurs, several wavelengths are used together (S2, abstract). This is the manual's reflectometry idea. No modulation depth is published.
- **How to tell fringes from plasma changes.** The published discriminator is the wavelength scaling of the period over several cycles (S1). With 149 nm of oxide there is about one cycle in the blue and half a cycle in the red, so that test is not available. Multi-wavelength fitting with a known film (S2) is the only published route for less than a cycle.
- **Laser or broadband interferometry** counts ripples in a transparent film through a small spot and does not depend on plasma chemistry; OES endpoint needs large open area and relies on exposing the layer below (S24).

Session 1 against this: dips of 7 to 14 % in five blue/UV channels, in wavelength order, are 4 to 7 times larger than the one published measurement and close to the theoretical maximum for a view filled by the wafer (20 to 25 % [my calc]). The top-down fibre makes large fringes possible. The audit shows that with five channels the ordering cannot be separated from emitter type, and that the line's agreement with the F20 thickness and the event time is one coincidence with a chance level of 2 to 15 %. **Old claim 14 stays "confirmed in principle, plausible on this tool".** A thicker oxide (two or more blue cycles) and a bare-silicon control are what the literature's own method requires.

### 3.5 Etch rate at 100 W ICP, 20 W bias, about 8 mTorr

| Source | Tool and gas | Conditions | SiO2 rate | Silicon |
|---|---|---|---|---|
| S5 (read) | Oxford 100 ICP, CF4/O2 50/5 | 10 mTorr, 500 W ICP + 100 W bias | 94 nm/min (full oxide wafer), 114 nm/min (5 % oxide area) | 165 nm/min; SiO2:Si about 1:1.5 to 1.7 |
| S6 (read) | Oxford Plasmalab 80 + small ICP, CHF3/Ar | 9 mTorr, 600 W ICP + 20 W bias | 72 nm/min | |
| S6 (read) | same, CF4-based | under 50 W bias and 15 mTorr | **not reported: unstable, not repeatable** | |
| S7 (fetched) | planar ICP, CF4/Ar 50/50 | 4 to 12 mTorr, 200 to 600 W, 200 W bias | figures only | SiO2:Si 1.16 to 1.3 |
| S8 (snippet) | Panasonic ICP, CHF3/CF4 | 3.8 mTorr, 900 W + 50 W | 134 to 176 nm/min | about 138 nm/min |
| S9 (snippet) | capacitive RIE, CF4 | not seen | 53 nm/min | 45 nm/min |
| S4 (read) | teaching figure, CF4 RIE | 25 mTorr | about 40 to 60 nm/min | similar |

- Nothing is published at 100 W plus 20 W in CF4/Ar. Scaling the ICP numbers down by power gives roughly 15 to 50 nm/min. **Both 39 to 47 and 7 to 21 nm/min are inside the plausible band.**
- Twenty watts on a 100 mm holder is 0.25 W/cm2, a normal power density for capacitive RIE [my inference], and capacitive CF4 etchers are reported at about 40 to 60 nm/min (S4, S9; their power and pressure were not seen, so the link to our power density is not sourced). This is why the 166 s bias-only phase cannot be assumed to etch nothing [audit 3.5].
- S5 gives a measured loading effect for oxide itself: 17 % slower with a full wafer of oxide than with 5 %.
- Plain CF4 etches silicon about as fast as oxide (S4, S5, S7, S9). So if the oxide cleared early, the silicon was etched at a comparable rate for the rest of the run.
- Ion-flux check [my calc]: 44 nm/min needs ion flux times yield of 0.26 mA/cm2; 15 nm/min needs 0.09. Both are reachable. DC bias, which is not logged, is the missing number.
- S6's instability report is the nearest thing to a warning for this recipe.

### 3.6 Seasoning, first run after a vent, and non-wafer transients

- Wall condition changes radical densities in fluorocarbon ICPs (S18, S19; old review's 12 % oxide-rate figure stands, not re-checked).
- Air and water left on the walls after a vent show as N2 337, OH 309, H 656 and, with fluorocarbon, CN 387 (S20 for CN). The halving of 336.9 nm over Session 1 is the usual picture of desorbing air.
- **No source gives a time scale, and none describes a sharp step from desorption alone.** Desorption is normally a smooth decay. A step needs a threshold: a film burning through, a mode change, or a surface clearing [inferred].
- The quartz window of the ICP source is silicon dioxide, about six times the area of the wafer (manual), and is etched slowly throughout. It is a steady oxygen and SiF source that never "clears" [inferred].
- Low-pressure inductive discharges in electron-attaching gases have a window of instability near the capacitive-to-inductive transition (S17). A mode jump would move argon lines by tens of percent or more; in Session 1 they moved by a few percent, so a gross mode jump is not supported.
- Session 1 against this: the smooth decay of the nitrogen-like channels fits desorption. The two-level step at 188 to 226 s is not something the seasoning literature predicts or excludes.

### 3.7 Flow-based pressure control and actinometry

- F/Ar actinometry (703.7/750.4) was validated mostly at 100 to 1,000 mTorr and low power; at low pressure, excitation by break-up of CF4 can add to F emission [recall]; argon lines other than 750.4 can behave differently (S25).
- Actinometry assumes a known argon fraction. The PID raised both flows by 20 % at a nearly constant ratio, so the feed fraction held.
- Session 1 adds a measurement: after the event, the F/Ar ratios do not track the flow or the gauge (fitted exponents 0.0 and about 0.1; audit 3.7). The 21 % step cannot come from the PID. The slow fall afterwards is not explained by flow either; part of it looks like decaying background under the windows.
- The process gauge is used at 0.1 % of its full scale and its read-out steps by 0.6 mTorr whenever the RF system is active (audit 3.3). A PID that integrates that reading for 14 minutes moves the flows for reasons unrelated to the chamber. The old review's verdict 11 ("turn the PID off: refuted as a default") needs a qualifier: for a short etch, fixed flows with GV1 set by hand may be the steadier choice. Test it once (audit 5.4 D).

### 3.8 Filmetrics F20 at the thin end

- Standard F20 range: 15 nm to 70 um; the UV version goes down to 1 nm (S23, snippet). Quoted accuracy "the greater of 0.4 % or 1 nm" is for thick oxide.
- So "0.0 nm" from a standard F20 with a 2-hour-old baseline means "below about 15 nm", not zero. Always measure a bare silicon wafer in the same sitting.

### 3.9 Endpoint rules

- US6969619 as fetched reads that the maximum time is "20% to 50% of" the average clearing time. The old review guessed "20 to 50 % longer than". The text does not say "longer". **Drop that number.** Choose the time cap from this tool's own scatter.
- Goodlin (S3): the two noise types are uncorrelated sensor noise and correlated drift, and a slope (high-pass) filter is the remedy for drift. This supports slope rules over level rules, as analysis B found.
- Oxford (S24): OES endpoint wants full wafers or large open area and relies on exposing the layer below.

## 4. Session 1 against the literature

**Agrees**

- Fluorine-window emission falls when silicon would be exposed, and stays low (3.1).
- A blanket clear in a CF4/Ar ICP changes many signals at once (S10, S11).
- 439.4 nm does not fall (expected in non-selective CF4).
- Ratios to argon do not remove drift (S3's point about correlated drift).
- Nitrogen-like emission decays through the first run after a vent (3.6).
- An F20 floor reading after the etch (3.8).

**Contradicts or is not predicted**

- The 297.7 nm "CO" window did not fall. Either it is not CO (likely, 3.3) or the oxide did not clear then.
- 387 nm rose by two thirds. No source predicts this at an oxide clear.
- The dips are 4 to 7 times deeper than the only published OES fringes.
- The implied rate is 2 to 6 times the tool's own history. The literature allows it and does not explain the difference.
- The old review expected a small, slow chemistry change. Session 1 showed a large, fast one.

**The literature cannot say**

1. The measured sign and size of F/Ar across an oxide-on-silicon clear in plain CF4/Ar in an ICP. No primary trace was found.
2. Whether 20 % is the right size for a 100 mm wafer here. It depends on the dissociation at 100 W and on the silicon rate.
3. Any oxide rate at 100 W ICP plus 20 W bias in CF4/Ar.
4. What a 20 W bias-only CF4 plasma at 1 to 7 mTorr does to oxide.
5. The fringe depth for a fibre looking down through an ICP lid at a blanket wafer.
6. Whether a wall or window process can switch sharply about 3 minutes after ignition.
7. Why 387 nm would rise at a clear.
8. Which windows carry nitrogen bands in our spectrum. That needs a saved spectrum.
9. Whether this recipe sits near an instability.
10. What a new turbo does (nothing found; the old review's residence-time argument stands).

## 5. Changes to the old review's claims table

| # | Old claim and verdict | New verdict | Why |
|---|---|---|---|
| (3.1 text) | "Fluorine rises slightly at clear" (no verdict given) | **REFUTED as a sourced statement; replace with "falls or stays flat in plain CF4"** | 3.1 |
| 1 | CO falls at clear: confirmed in principle | Unchanged. Add: **the 297.7 nm window is not a clean CO channel when nitrogen is present** | 3.3; Session 1 |
| 4 | F 704 / Ar 750 falling to 95 % marks clear: plausible, weak | **Direction supported for CF4; the size does not transfer.** USC's 5 % is a selective CHF3 process. In plain CF4 a full wafer may give far more. | 3.1; Session 1 (about 20 %, unvalidated) |
| 5 | Ar 750.4 is the right reference | Unchanged. Add: 706.7 nm is not a pure ground-state line; use 703.4/706.9 for cancelling optics only, 750.6 for actinometry | S25, recall |
| 8 | CN 387 marks resist: refuted for this tool | Unchanged. Add: the 387 nm window may also carry ionised-nitrogen emission; its 61 to 67 % rise in Session 1 is unexplained by any source | S20, S28 |
| 9 | Wall polymer changes oxide rate, about 12 % | Unchanged. Add: one thesis found CF4 at low bias and low pressure not repeatable | S6 |
| 10b | Rate rose from 7 to 15 nm/min because of the turbo: unverified | Unchanged. Add: **Session 1 does not measure a rate.** If its event was the clear, the rate was 23 to 47 nm/min depending on the bias-only phase (audit 3.5) | audit |
| 11 | Turn the PID off: refuted as a default | **Qualified:** worth one fixed-flow test, because the PID integrates a noisy gauge reading | 3.7; audit 3.3 |
| 12 | Arming delay, normalisation and persistence prevent false triggers: confirmed as vendor practice | Unchanged. **Remove the "20 to 50 %" maximum-time detail.** Add: prefer a slope rule (S3) | 3.9 |
| 14 | Wafer-reflected plasma light gives thickness fringes that stop at clear: confirmed in principle, plausible on this tool | **Unchanged in verdict.** Add the measured size (2 % or less, side view), the null result on an inductive tool from the side, and that Session 1's pattern is suggestive (chance 2 to 15 %) and cannot be separated from emitter type with five channels | S1, S2; audit 3.4 |
| (3.1 text) | "Expect a CO step of a few percent at best" | **Too cautious for a full blanket wafer** in plain CF4; size unknown | S10, S11; 3.1 |
| (section 5) | 297.5 nm as "CO, clear of argon"; 439.6 as "possible silicon-exposure marker" | Keep the windows for comparability. Do not interpret either without a spectrum | 3.3 |

Wafer size correction for anything computed here or in the old review: the substrate holder is 100 mm (manual). The tool accepts up to 150 mm; our wafers are 100 mm.

## 6. What to read next, if access can be found

Rose-Hulman library access or an interlibrary request would open the papers that answer the main question directly:

1. Mogab, "The loading effect in plasma etching", J. Electrochem. Soc. 124, 1262 (1977).
2. Marcoux and Foo, "Methods of end point detection for plasma etching", Solid State Technology, April 1981.
3. Litvak, "End point control via optical emission spectroscopy", J. Vac. Sci. Technol. B 14, 516 (1996).
4. Sobolewski and Lahr (S11), full text: CF4/Ar, oxide on silicon, ICP with bias, which is our case.
5. Standaert et al. 1998 and Schaepkens et al. 1999 (Oehrlein group) for silicon under fluorocarbon ICP plasmas.
6. Pearse and Gaydon, "The Identification of Molecular Spectra", for the band positions marked recall in 3.3.
7. The archive paper not yet read: `OES_diagnostics_as_a_universal_technique_to_contro.pdf`.
