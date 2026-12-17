import os
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","..","Session 2")
sec=lambda s:(lambda p:int(p[0])*3600+int(p[1])*60+int(p[2]))(s.split(":"))
v=[]
for l in open(os.path.join(D,"pressureplasmicongraphexport.txt")).read().splitlines()[1:]:
    p=l.split("\t")
    if p[0].strip(): v.append((sec(p[0])-sec("11:30:24"),float(p[1].split()[0])))
v=[(t,x) for t,x in v if -30<=t<=200]
R,K,G,B="#B50938","#171717","#666666","#315578"
plt.rcParams.update({"font.family":"Arial","font.size":14,"axes.spines.top":False,"axes.spines.right":False})
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.6),dpi=200)
t=[x for x,_ in v];y=[x*1e3 for _,x in v]
a.plot(t,y,c=B,lw=2.2);a.axvline(0,c=G,ls="--",lw=1);a.axvline(69,c=G,ls="--",lw=1)
a.text(1,7.2,"GV1 closing\n11:30:24",fontsize=11,color=G);a.text(71,5.5,"GV1 reopened\n11:31:33",fontsize=11,color=G)
a.set_xlabel("seconds after GV1 closing began");a.set_ylabel("Vacuum pressure (mTorr)");a.set_title("Linear scale",fontsize=14)
b.semilogy(t,[x*1e-3 for x in y],c=B,lw=2.2);b.axvline(0,c=G,ls="--",lw=1);b.axvline(69,c=G,ls="--",lw=1)
b.axhline(1e-3,c=R,lw=1,ls=":");b.text(120,1.15e-3,"1 mTorr (gauge reliable below)",color=R,fontsize=11)
b.set_xlabel("seconds after GV1 closing began");b.set_ylabel("Vacuum pressure (Torr)");b.set_title("Log scale",fontsize=14)
b.text(72,2e-4,"back to 1e-4\nwithin ~2 min",fontsize=11,color=K)
fig.suptitle("Leak-up test, 2026-12-09: 7.7 mTorr/min linear rise from 1.0e-4 Torr (turbo on, no gas)",fontsize=13,color=R,fontweight="bold")
fig.tight_layout(rect=(0,0,1,0.94));fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)),"leak_up_test_2026-12-09.png"))
