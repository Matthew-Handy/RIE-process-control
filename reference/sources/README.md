# Sources

What we have cited or used to check something. Links only: most of these are copyrighted, so copies are not stored here.
"Depth read" is what was recorded at the time (for example a snippet is not a full read). Check the original before relying on a number. Many pages were gathered and summarised with AI help. Some publisher sites block automated link checks but may open in a browser.

## Stored in this repo (`reference/`)

| Document | Used for |
|---|---|
| [FLRIE300-C operation manual](../FLRIE300C_Operation_Manual_Plasmionique.pdf) | Gas and pressure control, recipes, data logging |
| [OES Capture user manual](../OES_Capture_User_Manual.pdf) | Spectrometer software, trend buffer, export |
| [SOP Rev 5](../FLRIE300C_SOP_Rev5_login_label_redacted.docx) | Operating and safety steps |

## Our own measurements used as sources

- Lab data in [`data/`](../../data/README.md), including last quarter's spectra (line width, pixel spacing, wavelength offset).
- NIST line-list query results as downloaded: [`nist_raw/`](../../toby/analysis/2026-12-02_session1/tables_D/nist_raw).

## Line identification and spectroscopy

| Source | Depth read | Used in |
|---|---|---|
| [Sobolewski, "Origin of electrical signals for plasma etching endpoint detection", Appl. Phys. Lett. 99 (2011)](https://www.nist.gov/node/1197086) | abstract | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [Sobolewski and Lahr, J. Vac. Sci. Technol. A 30 (2012)](https://www.nist.gov/node/1197081) | abstract | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [Booth, Cunge, Chabert, Sadeghi, "CFx radical production and loss in a CF4 reactive ion etching plasma: fluorine rich conditions", J. Appl. Phys. 85, 3097 (1999)](https://www.researchgate.net/figure/Atomic-fluorine-density-profiles-determined-using-actinometry-with-the-7504-nm-emission_fig3_230960664) | snippet only | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [Steinbruchel and Curtis, "The role of F atoms in the reactive sputter etching of silicon dioxide", MRS Proc. 76, 179 (1986)](https://www.cambridge.org/core/journals/mrs-online-proceedings-library-archive/article/role-of-f-atoms-in-the-reactive-sputter-etching-of-silicon-dioxide-langmuir-probe-and-optical-actinometry-measurements/5DA1CEC3BE6D8F2AC81436B68FEAEFFF) | abstract | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [US7456939 (CN emission as an air-leak indicator)](https://patents.google.com/patent/US7456939) | snippet | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md), [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md), [OES_LINE_IDENTIFICATION_AND_CANDIDATES](../../toby/research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) |
| [US6982175, US5980767 (SiF near 440 nm in silicon and oxide etch endpoints)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6982175) | snippet | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [IBM, "Observations of argon emission lines used for fluorine atom actinometry in low power rf discharges"](https://research.ibm.com/publications/observations-of-argon-emission-lines-used-for-fluorine-atom-actinometry-in-low-power-rf-discharges) | snippet | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md), [OES_LINE_IDENTIFICATION_AND_CANDIDATES](../../toby/research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) |
| [Plasma-jet study reporting CN violet overlapped with N2+ first negative and N2 second positive between 380 and 400 nm, Plasma Chem. Plasma Process. (2017)](https://link.springer.com/10.1007/s11090-017-9867-x) | snippet | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md), [OES_LINE_IDENTIFICATION_AND_CANDIDATES](../../toby/research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) |
| [N2 band tables: Lofthus and Krupenie, J. Phys. Chem. Ref. Data 6 (1977)](https://srd.nist.gov/jpcrdreprint/1.555546.pdf) | located, not opened | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md), [OES_LINE_IDENTIFICATION_AND_CANDIDATES](../../toby/research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) |
| [Francis et al. 1998; AVS 2019 paper PS-WeA3](https://www.epjap.org/10.1051/epjap:1998266) | search summary; helper read | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md) |
| [Francis et al. 1998; AVS 2019 paper PS-WeA3](https://www2.avs.org/symposium2019/Papers/Paper_PS-WeA3.html) | search summary; helper read | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md) |
| [NIST Atomic Spectra Database, version 5.x, Lines query (Kramida, Ralchenko, Reader and NIST ASD Team). Form](https://physics.nist.gov/PhysRefData/ASD/lines_form.html) | Fetched | [OES_LINE_IDENTIFICATION_AND_CANDIDATES](../../toby/research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) |
| [P. H. Krupenie, "The Band Spectrum of Carbon Monoxide", NSRDS-NBS 5 (1966)](https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds5.pdf) | Fetched | [OES_LINE_IDENTIFICATION_AND_CANDIDATES](../../toby/research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) |
| [J. S. A. Brooke, R. S. Ram, C. M. Western, G. Li, D. W. Schwenke, P. F. Bernath, "Line lists for the A-X (red) and B-X (violet) systems of CN ...", ApJS (2014),...](https://arxiv.org/pdf/1408.3828) | Snippet | [OES_LINE_IDENTIFICATION_AND_CANDIDATES](../../toby/research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) |
| [SiF A²Σ⁺-X²Π (0,0) at 436.8 nm: J. Chem. Soc. Faraday Trans. 2, 82, 937 (1986)](https://pubs.rsc.org/en/Content/ArticleLanding/1986/F2/F29868200937) | Snippet | [OES_LINE_IDENTIFICATION_AND_CANDIDATES](../../toby/research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) |
| [US Patent 4,637,938 (SiF excitation at 436.8 and 440.0 nm)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4637938) | Snippet | [OES_LINE_IDENTIFICATION_AND_CANDIDATES](../../toby/research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) |
| [F emission and actinometry study](https://www.ispc-conference.org/ispcdocs/ispc10/content/10/10-2.1-5.pdf) | not recorded | [ENDPOINT_ROADMAP_S03_S10](../../toby/research/ENDPOINT_ROADMAP_S03_S10.md) |

## Endpoint methods

| Source | Depth read | Used in |
|---|---|---|
| [Samara, de Marneffe, el Otell, Economou, "In-situ monitoring of etch uniformity using plasma emission interferometry", J. Vac. Sci. Technol. B 33, 031206 (2015)](https://www.chee.uh.edu/sites/chbe/files/faculty/node/situ-monitoring-etch-uniformity.pdf) | read (whole letter) | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [Mackenzie, Johnson, Johnson, Martinez (Plasma-Therm), "Real-Time Plasma Deposition Thickness Control using In Situ Optical Emission Interferometry", AVS 2012, PS1-TuM4](https://www2.avs.org/symposium2012/Papers/Paper_PS1-TuM4.html) | abstract | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [Goodlin, Boning, Sawin, "Quantitative analysis and comparison of endpoint detection based on multiple wavelength analysis", ECS 2002](https://mtlsites.mit.edu/researchgroups/Metrology/PAPERS/ECS02-Endpoint-Goodlin.pdf) | read (introduction and experiment) | [ENDPOINT_ROADMAP_S03_S10](../../toby/research/ENDPOINT_ROADMAP_S03_S10.md), [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [US6969619 (endpoint algorithm)](https://patents.google.com/patent/US6969619) | fetched, summarised (first 60 % of the t | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md), [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [Oxford Instruments blog, "Automatic endpoint detection", 2020](https://plasma.oxinst.com/blog/2020/automatic-endpoint-detection) | fetched, summarised | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [US5290383](https://patents.google.com/patent/US5290383A/en) | helper read | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md) |
| [US6190927,  and US6969619](https://patents.google.com/patent/US6190927) | helper read, partial | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md) |
| [USC Nanofab OES SOP](https://wiki.nanofab.usc.edu/images/e/e2/OES_SOP.pdf) | read in full | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md), [OES_LINE_IDENTIFICATION_AND_CANDIDATES](../../toby/research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) |
| [US4493745,  ; US7746473,  ; Goodlin et al., AVS 2000 abstract PS1+MS-WeA10](https://patents.google.com/patent/US4493745) | helper read; abstract | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md), [OES_LINE_IDENTIFICATION_AND_CANDIDATES](../../toby/research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) |
| [US4493745,  ; US7746473,  ; Goodlin et al., AVS 2000 abstract PS1+MS-WeA10](https://patents.google.com/patent/US7746473) | helper read; abstract | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md) |
| [US12046522](https://patents.google.com/patent/US12046522) | helper read | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md) |
| [US5310454](https://patents.google.com/patent/US5310454) | snippet | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md) |
| [US4328068,  ; US7456939,  ; US6716302](https://patents.google.com/patent/US4328068) | search summary; snippet | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md) |
| [US4328068,  ; US7456939,  ; US6716302](https://patents.justia.com/patent/6716302) | search summary; snippet | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md) |

## Etch chemistry, rates and damage

| Source | Depth read | Used in |
|---|---|---|
| [L. Fuller, "Plasma Etching" lecture notes, RIT, 2013](https://people.rit.edu/lffeee/Plasma_Etch.pdf) | read (pp. 17-20, 53-60) | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [Utah Nanofab, "Oxford 100 Material Etch Rates", 2011](https://www.nanofab.utah.edu/wp-content/uploads/2022/10/Oxford-100-Material-Etch-Rates-Aug-2011.pdf) | read (whole sheet) | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [A. B. M. K. Alam, "Etching Process Development of SiO2 Etching Using Inductively Coupled Plasma", MSc thesis, Univ. of Eastern Finland, 2015](https://erepo.uef.fi/server/api/core/bitstreams/dbf96830-3f8f-40cf-b06c-d0da2149bd80/content) | read (sections 3.2, 4.0-4.2) | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [Lim, Choi, Efremov, Kwon, "Dry Etching Performance and Gas-Phase Parameters of C6F12O + Ar Plasma in Comparison with CF4 + Ar", Materials 14 (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8037253) | fetched, summarised | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [UCSB Nanofab wiki, ICP etch recipes and SiO2 test data](https://wiki.nanofab.ucsb.edu/wiki/ICP_Etching_Recipes) | snippet | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [Zhang and Watson, "Reactive Ion Etching Selectivity of Si/SiO2: Comparing of two fluorocarbon gases CHF3 and CF4", Penn protocol, 2019](https://repository.upenn.edu/scn_protocols/55) | snippet (conditions not seen) | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [d'Agostino, Cramarossa, De Benedictis, Ferraro, "Spectroscopic diagnostics of CF4-O2 plasmas during Si and SiO2 etching processes", J. Appl. Phys. 52, 1259 (1981)](https://www.osti.gov/biblio/6563638) | abstract | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md), [OES_LINE_IDENTIFICATION_AND_CANDIDATES](../../toby/research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) |
| [Mogab, "The loading effect in plasma etching", J. Electrochem. Soc. 124, 1262 (1977)](https://www.bohrium.com/paper-details/the-loading-effect-in-plasma-etching/812079939661594626-4308) | snippet of abstract | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| ["Silicon etching mechanism and anisotropy in CF4+O2 plasma", J. Appl. Phys. 54, 5966 (1983)](https://researcher.watson.ibm.com/publications/silicon-etching-mechanism-and-anisotropy-in-cflessinfgreater4lessinfgreaterolessinfgreater2lessinfgreater-plasma) (link did not open on 2026-12-16) | snippet of abstract | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [O'Neill and Singh, "Role of the chamber wall in low-pressure high-density etching plasmas", J. Appl. Phys. 77, 497 (1995)](https://researcher.ibm.com/publications/role-of-the-chamber-wall-in-low-pressure-high-density-etching-plasmas) (link did not open on 2026-12-16) | snippet of abstract | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [Schaepkens, Bosch, Standaert, Oehrlein, "Influence of reactor wall conditions on etch processes in inductively coupled fluorocarbon plasmas", J. Vac. Sci. Technol. A...](https://research.tue.nl/en/publications/4facaf2e-16d0-4293-811e-fc7c7b395b28) | snippet of abstract | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [MRS Proc. 569, 89, "In-situ spectroscopic ellipsometry and optical emission studies of CF4/O2 plasma etching of silicon nitride"](https://link.springer.com/article/10.1557/PROC-569-89) | snippet | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [Mogab, Adams, Flamm, "Plasma etching of Si and SiO2: the effect of oxygen additions to CF4 plasmas", J. Appl. Phys. 49, 3796 (1978)](https://www.osti.gov/biblio/6927381) | snippet of abstract | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [J. W. Coburn and M. Chen, "Optical emission spectroscopy of reactive plasmas: a method for correlating emission intensities to reactive particle density", J. Appl....](https://joomla.iupac.org/publications/pac/1985/pdf/5709x1265.pdf) | Snippet | [OES_LINE_IDENTIFICATION_AND_CANDIDATES](../../toby/research/OES_LINE_IDENTIFICATION_AND_CANDIDATES.md) |
| [Oxford Instruments' manual, p. 178](https://www3.nd.edu/~dheemstr/equipment/etch_oxford/operation_manual.pdf#page=178) | not recorded | [BREAKTHROUGH_AND_SILICON_LOSS](../../toby/research/BREAKTHROUGH_AND_SILICON_LOSS.md) |
| [Buffered HF surface research](https://www.sciencedirect.com/science/article/pii/S003960280300952X) | not recorded | [BREAKTHROUGH_AND_SILICON_LOSS](../../toby/research/BREAKTHROUGH_AND_SILICON_LOSS.md) |
| [IBM's silicon-loading experiments](https://research.ibm.com/publications/the-effect-of-cathode-materials-on-reactive-ion-etching-of-silicon-and-silicon-dioxide-in-a-cflessinfgreater4lessinfgreater-plasma) | not recorded | [BREAKTHROUGH_AND_SILICON_LOSS](../../toby/research/BREAKTHROUGH_AND_SILICON_LOSS.md), [ENDPOINT_ROADMAP_S03_S10](../../toby/research/ENDPOINT_ROADMAP_S03_S10.md) |
| [Published plasma results](https://research.ibm.com/publications/fluorocarbon-high-density-plasmas-ii-silicon-dioxide-and-silicon-etching-using-cflessinfgreater4lessinfgreater-and-chf) | not recorded | [BREAKTHROUGH_AND_SILICON_LOSS](../../toby/research/BREAKTHROUGH_AND_SILICON_LOSS.md) |
| [Materials 2021, CF₄/Ar results](https://www.mdpi.com/1996-1944/14/6/1432) | not recorded | [ENDPOINT_ROADMAP_S03_S10](../../toby/research/ENDPOINT_ROADMAP_S03_S10.md) |
| [Levko & Raja, 2022](https://doi.org/10.1116/6.0001745) | not recorded | [ENDPOINT_ROADMAP_S03_S10](../../toby/research/ENDPOINT_ROADMAP_S03_S10.md) |
| [Shallow-junction RIE damage study](https://www.cambridge.org/core/journals/mrs-online-proceedings-library-archive/article/abs/reactive-ion-etching-damage-to-shallow-junctions/412AE24D091B8516D864BA6C963D42F9) | not recorded | [ENDPOINT_ROADMAP_S03_S10](../../toby/research/ENDPOINT_ROADMAP_S03_S10.md) |

## Chamber walls, plasma stability and control

| Source | Depth read | Used in |
|---|---|---|
| [Chabert, Lichtenberg, Lieberman and co-workers, instabilities in electronegative inductive discharges (AVS 2001 PS2-WeM3; J. Vac. Sci. Technol. A 21, 2003)](https://www2.avs.org/symposium2001/Papers/Paper_PS2-WeM3.html) | abstract and snippet | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |

## Instruments and software

| Source | Depth read | Used in |
|---|---|---|
| [Filmetrics / KLA F20 datasheet; Univ. of Wisconsin F20 page](https://kla.com/wp-content/uploads/Filmetrics_Datasheet_-_F20_Q8n.pdf) | snippet | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [Filmetrics / KLA F20 datasheet; Univ. of Wisconsin F20 page](https://wcnt.wisc.edu/nanofabrication/metrology/filmetrics-f-20-optical-reflectometer/) (link did not open on 2026-12-16) | snippet | [LIT_REVIEW_UPDATE_2026-12-02](../../toby/research/LIT_REVIEW_UPDATE_2026-12-02.md) |
| [KLA F20 family specifications, p. 2](https://www.kla.com/wp-content/uploads/Filmetrics_Datasheet_-_F20_Q8n.pdf#page=2) | not recorded | [AUDIT](../../toby/analysis/2026-12-15_audit/AUDIT.md), [BREAKTHROUGH_AND_SILICON_LOSS](../../toby/research/BREAKTHROUGH_AND_SILICON_LOSS.md) |
| [ASEQ Instruments LR1 product page](https://www.aseq-instruments.com/LR1.html) | not recorded | [LOGGING_QUESTIONS_RESOLVED](../../toby/research/LOGGING_QUESTIONS_RESOLVED.md) |
| [Spectragryph acquisition help](https://effemm2.de/spectragryph/about_help_manual_acquire.html) | not recorded | [LOGGING_QUESTIONS_RESOLVED](../../toby/research/LOGGING_QUESTIONS_RESOLVED.md) |
| [OceanView saving, Ocean Optics tech tip](https://www.oceanoptics.com/?p=545) | not recorded | [LOGGING_QUESTIONS_RESOLVED](../../toby/research/LOGGING_QUESTIONS_RESOLVED.md) |

## Other

| Source | Depth read | Used in |
|---|---|---|
| [US4493745,  ; US7746473,  ; Goodlin et al., AVS 2000 abstract PS1+MS-WeA10](https://www2.avs.org/symposium2000/Papers/Paper_PS1+MS-WeA10.html) | helper read; abstract | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md) |
| [Lee et al. 1999,  ; Agarwal and Kushner 2008; Klimecky et al.; Schaepkens et al. (no links recorded for the last three)](https://link.springer.com/article/10.1023/A:1021699826946) | search summary; as cited by the analysis | [LITERATURE_REVIEW](../../toby/research/LITERATURE_REVIEW.md) |
| [Princeton EHS guidance](https://ehs.princeton.edu/laboratory-research/chemical-safety/chemical-specific-protocols/hydrofluoric-acid) | not recorded | [BREAKTHROUGH_AND_SILICON_LOSS](../../toby/research/BREAKTHROUGH_AND_SILICON_LOSS.md) |

## Cited without a public link

| Source | Note |
|---|---|
| Osipov et al., Scientific Reports 12, 5287 (2022), [doi:10.1038/s41598-022-09266-x](https://doi.org/10.1038/s41598-022-09266-x) | Kept in last quarter's literature folder. OES to judge Si etch profile |
| K. D. Mackenzie et al., CS MANTECH 2013, real-time thickness control by optical emission interferometry | Kept in last quarter's literature folder |
| Coburn and Chen, J. Appl. Phys. 51, 3134 (1980), [doi:10.1063/1.328060](https://doi.org/10.1063/1.328060) | F/Ar actinometry. Not opened; content taken from a review |
| "2024 RIE with OES" (lab document) | Earlier work on this tool, not uploaded |
| Agarwal and Kushner 2008; Klimecky et al. | Chamber-wall studies, cited second-hand, not re-checked |

## Added 2026-12-17

The Session 3 analysis has its own source table with read depth: [S3_ANALYSIS](../../toby/analysis/2026-12-17_session3/S3_ANALYSIS.md).
