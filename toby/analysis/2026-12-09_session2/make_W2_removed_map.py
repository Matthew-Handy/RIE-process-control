import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Circle
pos=[("C",0,0),("Lp",-1,0),("Le",-2,0),("Re",2,0),("Rp",1,0),("Bp",0,-1),("Be",0,-2),("Tp",0,1),("Te",0,2)]
b=[167.10,169.14,167.09,166.44,161.66,172.63,169.39,169.39,160.45]
a=[75.79,76.06,77.61,74.75,76.49,82.28,84.51,73.01,69.08]
r=[x-y for x,y in zip(b,a)]
pl=[0,1,4,5,7]
fig,axs=plt.subplots(1,3,figsize=(13,4.6))
for ax,vals,title,vmin,vmax,cm in [(axs[0],b,"Before (nm)",158,175,plt.cm.RdYlBu_r),(axs[1],a,"After (nm)",66,88,plt.cm.RdYlBu_r),(axs[2],r,"Removed (nm)",83,98,plt.cm.viridis)]:
    ax.set_aspect("equal");ax.axis("off");ax.add_patch(Circle((0,0),50,fc="#F4F4F4",ec="#171717",lw=1.5))
    ax.plot([-35,35],[-44]*2,color="#B50938",lw=3);ax.text(0,-57,"FLAT",ha="center",color="#B50938",fontsize=9,weight="bold")
    for i,((n,x,y),v) in enumerate(zip(pos,vals),1):
        X=np.sign(x)*(22 if abs(x)==1 else 40 if abs(x)==2 else 0);Y=np.sign(y)*(22 if abs(y)==1 else 40 if abs(y)==2 else 0)
        ax.scatter(X,Y,s=1000,c=[v],cmap=cm,vmin=vmin,vmax=vmax,ec="#171717",zorder=3)
        ax.text(X,Y+2.5,f"{v:.1f}",ha="center",va="center",fontsize=8.5,weight="bold",zorder=4,color="white" if (cm==plt.cm.viridis and v<90) else "black")
        ax.text(X,Y-4.5,f"#{i}",ha="center",va="center",fontsize=7.5,color="#315578" if cm!=plt.cm.viridis else "#ddd",weight="bold",zorder=4)
    ax.set_xlim(-54,54);ax.set_ylim(-62,54);ax.set_title(title,fontsize=11)
axs[2].text(0,-72,f"plan-point mean removed {np.mean([r[i] for i in pl]):.1f} nm = {np.mean([r[i] for i in pl])/2:.1f} nm/min (120 s)\n#9 fit quality 0.795 (poor)",ha="center",fontsize=8.5)
plt.tight_layout();plt.savefig("W2_before_after_removed_2026-12-09.png",dpi=170,bbox_inches="tight",pad_inches=0.25)
