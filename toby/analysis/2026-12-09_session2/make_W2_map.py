import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Circle
P=[("Center",0,0,167.10),("Left plan",-1,0,169.14),("Left edge",-2,0,167.09),("Right edge",2,0,166.44),
   ("Right plan",1,0,161.66),("Bottom plan",0,-1,172.63),("Bottom edge",0,-2,169.39),
   ("Top plan",0,1,169.39),("Top edge",0,2,160.45)]
R=50;pl=22;ed=40
fig,ax=plt.subplots(1,2,figsize=(11,5.2),gridspec_kw={"width_ratios":[1.1,1]})
a=ax[0];a.set_aspect("equal");a.axis("off")
a.add_patch(Circle((0,0),R,fc="#F4F4F4",ec="#171717",lw=1.5))
a.plot([-35,35],[-R*0.88]*2,color="#B50938",lw=3);a.text(0,-R-6,"FLAT (toward you)",ha="center",color="#B50938",fontsize=10,weight="bold")
vals=np.array([p[3] for p in P]);cm=plt.cm.RdYlBu_r
for i,(n,x,y,v) in enumerate(P,1):
    r=pl if abs(x)+abs(y)==1 else (ed if abs(x)+abs(y)==2 else 0)
    X,Y=x*(r if abs(x)==1 else ed if abs(x)==2 else 0)/1,y*(r if abs(y)==1 else ed if abs(y)==2 else 0)/1
    X=np.sign(x)*(pl if abs(x)==1 else ed if abs(x)==2 else 0);Y=np.sign(y)*(pl if abs(y)==1 else ed if abs(y)==2 else 0)
    a.scatter(X,Y,s=1500,c=[v],cmap=cm,vmin=158,vmax=175,ec="#171717",zorder=3)
    a.text(X,Y+3,f"{v:.2f}",ha="center",va="center",fontsize=10,weight="bold",zorder=4)
    a.text(X,Y-4.5,f"#{i}",ha="center",va="center",fontsize=9,color="#315578",weight="bold",zorder=4)
a.set_xlim(-R-4,R+4);a.set_ylim(-R-12,R+6)
a.set_title("W2 before-map, nm (F20). #n = measurement order",fontsize=11)
b=ax[1];b.axis("off")
rows=[[str(i),p[0],f"{p[3]:.2f}","",""] for i,p in enumerate(P,1)]
t=b.table(cellText=rows,colLabels=["#","Position","Before","After","Removed"],loc="center",cellLoc="center")
t.auto_set_font_size(False);t.set_fontsize(10);t.scale(1,1.7)
for (r,c),cell in t.get_celld().items():
    cell.set_edgecolor("#bbb")
    if r==0: cell.set_facecolor("#F1F1F1");cell.get_text().set_color("#B50938");cell.get_text().set_weight("bold")
pl5=[P[i][3] for i in (0,1,4,5,7)];ed4=[P[i][3] for i in (2,3,6,8)]
b.text(0.5,0.02,f"Mean 9 = {np.mean(vals):.2f}   SD = {np.std(vals,ddof=1):.2f}   range {vals.min():.2f}-{vals.max():.2f}\n"
 f"5 plan-point mean = {np.mean(pl5):.2f}   4 edge mean = {np.mean(ed4):.2f}\n"
 "Fit quality 0.98-0.99. Positions schematic (radii not recorded).\nMapping inferred from the measuring sequence; repeat in this order.",
 ha="center",va="bottom",fontsize=8.5,transform=b.transAxes)
plt.tight_layout();plt.savefig("W2_before_map_2026-12-09.png",dpi=170)
