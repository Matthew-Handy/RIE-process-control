"""Session 2 (2026-12-09) run analysis from the exported PLASMICON graphs and OES log.
Inputs: ../../../Session 2/*  Output: S2_run_overview_2026-12-09.png + printed clear-time table."""
import csv,datetime as dt,statistics as st,os
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
D=os.path.join(os.path.dirname(__file__),"..","..","..","Session 2")
sec=lambda s:(lambda p:int(p[0])*3600+int(p[1])*60+int(p[2]))(s.split(":"))
ON=sec("11:41:47")
def cols(fn):
    L=open(os.path.join(D,fn)).read().splitlines();n=len(L[0].split("\t"))//2
    c=[[] for _ in range(n)]
    for l in L[1:]:
        p=l.split("\t")
        for k in range(n):
            if 2*k+1<len(p) and p[2*k].strip():c[k].append((sec(p[2*k])-ON,float(p[2*k+1].split()[0])))
    return c
P=cols("pressureplasmicongraphexport.txt");G=cols("gasplasmicongraphexport.txt")
base=dt.datetime(1899,12,30);short=["Ar750.6","F685.3","OH336.9","F703.4","Ha656.5","Hb700.6","CO297.7","SiF439.4","CO451.0","CH387.2","Ar706.9","Ar420.0"]
T=[];V=[]
for r in list(csv.reader(open(os.path.join(D,"OES_2026-12-09_S2_RUN1.csv"))))[1:]:
    x=base+dt.timedelta(days=float(r[0]));s=x.hour*3600+x.minute*60+x.second+x.microsecond/1e6-ON
    if -130<=s<=140:T.append(s);V.append([float(v) for v in r[1:]])
K={n:i for i,n in enumerate(short)}
def ser(n):return T,[v[K[n]] for v in V]
def smooth(y,w=4):return [st.mean(y[max(0,i-w):i+w+1]) for i in range(len(y))]
fig,ax=plt.subplots(2,2,figsize=(13,8.5))
a=ax[0,0];w=[(t,x*1e3) for t,x in P[1] if -130<=t<=140]
a.plot([t for t,_ in w],[x for _,x in w],c="#1f77b4",label="Process pressure (mTorr)");a.set_ylabel("mTorr");a.set_ylim(0,10)
b=a.twinx()
for k,c,l in ((0,"#2ca02c","MFC01 Ar"),(3,"#d62728","MFC04 CF4")):
    g=[(t,x) for t,x in G[k] if -130<=t<=140];b.plot([t for t,_ in g],[x for _,x in g],c=c,lw=1,label=l)
b.set_ylabel("sccm");a.axvspan(0,120,color="#ffd9a0",alpha=.5);a.axvline(0,c="k",lw=.8)
a.set_title("Pressure and flows (PLASMICON export). Shaded = ICP+bias on, 120 s");a.set_xlabel("s after ICP on (11:41:47)")
a.legend(loc="lower left",fontsize=8);b.legend(loc="center left",fontsize=8)
a=ax[0,1]
for n,c in (("Ar750.6","k"),("F703.4","#d62728"),("F685.3","#ff7f0e"),("SiF439.4","#9467bd"),("CH387.2","#8c564b"),("Ar420.0","#1f77b4"),("CO451.0","#17becf"),("OH336.9","#7f7f7f")):
    t,y=ser(n);a.plot(t,y,c=c,lw=.9,label=n)
a.set_xlim(-10,130);a.set_yscale("log");a.set_ylim(300,8e4);a.set_title("OES channels (raw counts, log)");a.set_xlabel("s after ICP on");a.legend(fontsize=7,ncol=2)
a=ax[1,0]
for n,d,c in (("F703.4","Ar750.6","#d62728"),("F685.3","Ar750.6","#ff7f0e"),("SiF439.4","Ar750.6","#9467bd"),("CH387.2","Ar750.6","#8c564b"),("Ar420.0","Ar750.6","#1f77b4"),("CO451.0","Ar750.6","#17becf")):
    t,y=ser(n);_,z=ser(d);r=[p/q if q>500 else float("nan") for p,q in zip(y,z)]
    r=smooth(r);i0=min(range(len(t)),key=lambda i:abs(t[i]-30));a.plot(t,[x/r[i0] for x in r],c=c,lw=1.2,label=f"{n}/{d}")
a.set_xlim(20,122);a.set_ylim(.6,1.4);a.axhline(1,c="gray",lw=.5);a.set_title("Ratios to Ar 750.6, normalised to +30 s");a.set_xlabel("s after ICP on");a.legend(fontsize=7,ncol=2)
a=ax[1,1]
after=[75.79,76.06,77.61,74.75,76.49,82.28,84.51,73.01,69.08];rem=[91.31,93.08,89.48,91.69,85.17,90.35,84.88,96.38,91.37]
pos=["#1 ctr","#2 L","#3 L edge","#4 R edge","#5 R","#6 B","#7 B edge","#8 T","#9 T edge"]
tc=[af/(r/120) for af,r in zip(after,rem)]
a.bar(range(9),tc,color="#9ecae1");a.set_xticks(range(9));a.set_xticklabels(pos,rotation=45,fontsize=8)
a.axhline(st.mean(tc),c="k",ls="--");a.set_ylabel("predicted clear time in a 2nd run (s)")
a.set_title("If W2 is re-run at 100 W/20 W: per-point clear time\n(remaining nm / local rate; dashed = mean)")
plt.tight_layout();plt.savefig(os.path.join(os.path.dirname(__file__),"S2_run_overview_2026-12-09.png"),dpi=140)
print("second-run clear time per point (s):",[round(x) for x in tc],"mean %.0f min %.0f max %.0f"%(st.mean(tc),min(tc),max(tc)))
pl=[0,1,4,5,7];print("plan-point mean",round(st.mean(tc[i] for i in pl)))
print("S1 implied clear time at 45.6 nm/min for 148.6 nm: %.0f s"%(148.6/45.6*60))
