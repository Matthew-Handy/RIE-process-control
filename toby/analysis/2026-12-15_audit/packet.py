from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor



for name,face in [('C','calibri'),('B','calibrib')]:
    pdfmetrics.registerFont(TTFont(name,'C:/Windows/Fonts/'+face+'.ttf'))
c=canvas.Canvas('SESSION_3_PACKET.pdf',pagesize=(612,792))
c.setTitle('Session 3 | Oxide endpoint field record')
ink='#152E43'; teal='#006963'; dim='#41596B'; rust='#AC451D'; light='#EDF4F5'; gray='#ABC0C6'
def line(x,y,z,Y,color=gray,w=.55):
    c.setStrokeColor(HexColor(color));c.setLineWidth(w);c.line(x,792-y,z,792-Y)
def box(x,y,w,h,col=light):
    c.setFillColor(HexColor(col));c.rect(x,792-y-h,w,h,fill=1,stroke=0)
def t(x,y,s,size=11,font='C',color=ink,limit=572):
    assert x+pdfmetrics.stringWidth(s,font,size)<limit+1,(s,x+pdfmetrics.stringWidth(s,font,size))
    c.setFont(font,size);c.setFillColor(HexColor(color));c.drawString(x,792-y,s)
def h(y,s):
    t(40,y,s,14,'B',teal)
def start(n,title,sub):
    box(40,29,22,4,teal)
    t(40,52,'NE490     /     FLRIE300-C     /     SESSION 03',10,'B',teal)
    t(447,52,'FIELD RECORD     0'+str(n)+' / 04',10,'B',dim)
    t(40,83,title,24,'B')
    t(40,103,sub,11,'C',dim)
    line(40,751,572,751)
    t(40,769,'15 DEC 2026     /     Plan v3, B1 v2     /     Sacrificial W2 only. Follow the current approved lab procedure.',9.5,'B',dim)
def check(y,s):
    c.setStrokeColor(HexColor(dim));c.rect(41,792-y,9,9,stroke=1,fill=0);t(59,y,s,11)
def row(y,fields):
    for x,label,z in fields:
        t(x,y,label,10.8,'B',dim)
        line(x+pdfmetrics.stringWidth(label,'B',10.8)+5,y+1,z,y+1)
def table(y,xs,labels,rows,step):
    box(40,y,532,21,ink)
    for x,s in zip(xs,labels):t(x+6,y+14,s,10,'B','#FFFFFF')
    y+=21
    for i,rr in enumerate(rows):
        if i%2==0:box(40,y,532,step,'#F1F6F6')
        for j,(x,s) in enumerate(zip(xs,rr)):
            t(x+6,y+step/2+4,s,10.3,'B' if j==0 else 'C',ink,(xs+[572])[j+1]-3)
        y+=step
        line(40,y,572,y)
    for x in xs[1:]:line(x,y-len(rows)*step,x,y)
start(1,'Capture the transition and what follows','One timed overetch on expendable W2 only. Keep B1 settings. Do not use on a device or junction wafer.')
row(132,[(40,'Run ID',236),(253,'Operator',411),(427,'Observer',571)])
box(40,149,532,72)
t(53,172,'08    GAS ONLY     02:00.00',16,'B',teal)
t(307,172,'15    PROCESS     04:30.00',16,'B',rust)
t(53,192,'Keep the 120 s hold. Change only the process dwell to 270 s on a named copy of Dec 9 B1.',11,'B')
t(53,208,'No second ignition, extra tail, optical command, flow change or tuning. See page 2 before Run.',11)
h(247,'Readiness and recording')
check(267,'Confirm W2 history, acceptable sacrificial loss, duty limits, cooling, alarms and approved recovery path.')
check(287,'Inventory oxide, control and witness stock. Request ellipsometer and profilometer time. Assign roles.')
check(307,'Check current DATALOG and OES disk records by advancing timestamps. Verify map, scan and saturation.')
check(327,'Check full recipe, actual gases, entry modes and readiness before the timed handoff. Follow lab SOP.')
h(355,'Protect the three-hour slot')
table(365,[40,110,349],['Minutes','Authorized operator','Student measurement lead'],[
('0-10','Review roles, limits and W2 identification','Draw flat and record coordinates'),
('10-30','Baseline, reference, map and B1 copy','Reseat center and suspect edge'),
('30-105','Pump-down, modes, logs and tag review','Predict first and last sites'),
('105-115','One timed run only if ready by 105','Record RF edges and pressure'),
('115-145','Approved closeout, unload and exports','Verify filenames and time coverage'),
('145-170','Repeat reference and registered map','Submit an independent film verdict'),
('170-180','Sign out and choose the S4 branch','One result and one open question')],22)
t(40,559,'If delayed, defer plasma and use the slot for metrology and controller checks. Never rush shutdown.',11,'B',rust)
h(588,'What would distinguish film timing from a chamber event?')
t(40,609,'Before Run, record a new W2 prediction. Previous local estimates span 91-119 s. Keep watching through',11)
t(40,625,'the old 188-226 s transition and its 44 s follow-up. Record both events if present. Timing alone is ambiguous.',11)
t(40,643,'When safe, save Trend then graph backups. Check native and OES disk logs for complete RF coverage.',11)
t(40,660,'Keep raw 451, 420 and 750.6 nm. Flag saturation. Compare both 451 ratios offline only.',11,'B',teal)
row(682,[(40,'Previous chamber use',280),(296,'Duty / loss allowance',572)])
row(704,[(40,'451 / 420 / 750.6 data and clipping flags',572)])
row(724,[(40,'Go / no-go and reason',571)])
c.showPage()
start(2,'Recipe comparison before Run','Source = saved Dec 9 B1 fixed-flow 2 min. Save As B1_S03_W2_270s_v2. Keep the original unchanged.')
t(40,129,'Open the copy, edit row 15 duration only, save the copy and reopen it. Verify time units and no unsaved',11)
t(40,145,'marker or loops. Capture overlapping views of 0-14 and 12-24 on both versions. Exclude credentials.',11)
table(160,[40,104,444,507],['Step','Expected on reopened copy','Source','Copy'],[
('0-1','VE04 open, VE01 open','',''),
('2-3','MFC01 Ar 5 sccm, MFC04 CF4 25 sccm','',''),
('4-6','Wait MFC01 PV 5, RF2 SV 20 W, wait MFC04 PV 25','',''),
('7','RF2 output FALSE. Bias off during the hold.','',''),
('8','Duration 02:00.00. Gas only. Manual target 8.0 mTorr.','',''),
('9','RF2 output TRUE. No added bias-only dwell.','',''),
('10','Pressure PID FALSE. Verify it was already off before Run.','',''),
('11-12','MATCH1 and MATCH2 Auto Tune TRUE','',''),
('13-14','RF1 SV 100 W, RF1 output TRUE','',''),
('15','Do process. Duration 04:30.00 on copy only.','02:00','04:30'),
('16-17','RF1 output FALSE, RF2 output FALSE','',''),
('18','Pressure PID FALSE','',''),
('19-20','MFC01 and MFC04 SV zero, in that order','',''),
('21-22','Wait MFC01 and MFC04 PV zero, in that order','',''),
('23-24','VE01 closed, VE04 closed','','')],21)
t(40,516,'Steps 18-24 are expected from the Dec 2 source photograph. The Dec 9 record ends at 17.',11,'B',rust)
t(40,533,'Reconcile differences on the actual machine before processing. A step jump is not a proven abort.',11)
h(562,'Confirm settings outside the step table')
check(583,'RF1 and RF2 initially off, pulsing off, PID initially off, matching auto, 40 mm position, 20 C chiller.')
check(603,'Current SOP and authorized response to an unready handoff verified. Step 8 ends on time alone.')
check(623,'Stored OES order unchanged. Seven-pixel average. Record exposure, averaging and optical geometry.')
t(40,643,'nm in order     750.6, 685.3, 336.9, 703.4, 656.5, 700.6, 297.7, 439.4, 451.0, 387.2, 706.9, 420.0',10.7,'B',teal)
row(671,[(40,'Photo IDs',241),(258,'Read-back initials',423),(439,'Time',572)])
row(696,[(40,'Actual scan settings',572)])
row(721,[(40,'Recipe-visible tags / freshness / independent timeout',572)])
c.showPage()
start(3,'Wafer evidence and event clock','Write times from the tool PC. Keep the optical verdict separate until the film verdict is recorded.')
row(131,[(40,'Run ID',212),(227,'Wafer / flat',378),(392,'F20 model',572)])
row(155,[(40,'Baseline times',242),(255,'Reference result',422),(435,'Fit rule',572)])
row(179,[(40,'Site radii / units',221),(235,'Stack model',393),(410,'Spectra folder',572)])
h(207,'Registered map')
t(40,225,'Prior site labels are inferred. Confirm order and coordinates. Record every poor fit and repeat.',10.8)
table(235,[40,131,212,279,351,416,480],['Site','x, y (mm)','Pre nm','Pre fit','Post nm','Post fit','Result / ID'],
[(s,'','','','','','') for s in ['1  Center','2  Left plan','3  Left edge','4  Right edge','5  Right plan','6  Bottom plan','7  Bottom edge','8  Top plan','9  Top edge']],22)
t(40,469,'Use R for measurable residual, M for meets agreed criterion, U for unresolved. A zero or poor fit alone is U.',10.5,'B',teal)
row(494,[(40,'Center reseats (nm)',280),(295,'Edge reseats (nm)',572)])
row(519,[(40,'Predicted first / last (s)',280),(295,'Film verdict + evidence',572)])
h(550,'Clock and decision record')
row(575,[(40,'Pump start',195),(211,'Base reached',374),(392,'Gas-only end',572)])
row(601,[(40,'RF1 on / off',279),(300,'RF2 on / off',572)])
row(627,[(40,'Pressure + units',202),(216,'Flows + units',396),(410,'DC bias / time',572)])
row(653,[(40,'Light on / off',273),(290,'Stop cause / clock',572)])
row(679,[(40,'Stopped indication / time',297),(314,'Hold end PV',572)])
row(705,[(40,'Offline call / no call / censored',304),(320,'Deviation / follow-up',572)])
t(40,733,'Capture source and units. A final positive forward-power sample does not establish a measured off edge.',10.5,'B',rust)
c.showPage()
start(4,'How much delay can the wafer tolerate?','Student worksheet. Own the measurements. The lead controls the tool, software and stop decisions.')
h(134,'Make a prediction before seeing the optical result')
t(40,155,'The chamber sees light from many surfaces. The last spot to clear and the first spot to lose silicon may',11)
t(40,171,'be far apart. Your task is to find the limiting sites and the uncertainty in their measurements.',11)
box(40,190,532,146)
t(52,210,'Earlier W2 projections at each local Dec 9 removal rate',11,'B',teal)
for j,(name,num) in enumerate([('8  Top plan',90.90),('1  Center',99.60),('6  Bottom plan',109.28),('7  Bottom edge',119.48)]):
    y=230+19*j
    t(51,y+3,name,10.4,'B')
    xx=160+(num-80)/50*348
    line(160,y,xx,y,gray,.7)
    box(xx-3,y-4,6,8,teal)
    t(xx+7,y+3,str(round(num,1))+' s',10,'B',teal)
for n in range(80,131,10):t(153+(n-80)/50*348,308,str(n),9.5,'C',dim)
t(52,327,'Seconds after RF1 marker. These are model predictions from four sites. Test them independently.',10)
row(360,[(40,'My first site / why',294),(308,'My last site / why',572)])
h(390,'Reseat and compare the same places')
table(403,[40,152,234,321,404,489],['Site','Read 1 nm','Read 2 nm','Read 3 nm','Fit range','Flag'],[
('1  Center','','','','',''),('9  Suspect edge','','','','',''),('7  Bottom edge','','','','',''),('8  Top plan','','','','','')],24)
t(40,541,'If short on time, prioritize center and #9. Keep all readings. Photograph or export the raw fits if permitted.',10.8)
t(40,558,'Compare the same coordinates by ellipsometry with a bare Si reference. Record the stack and spot size.',10.8)
row(585,[(40,'Instrument bookings / trainer',572)])
row(610,[(40,'Film verdict before seeing OES',572)])
h(641,'Build the control experiment')
t(40,662,'Leave W2 unmasked. Arrange a known step and profilometer training. Check AFM availability.',11)
t(40,678,'Later, compare protected sites at different end times. Does the Si-only rate predict the observed loss?',11)
row(707,[(40,'One result',572)])
row(731,[(40,'One uncertainty to resolve',572)])
c.showPage()
c.save()