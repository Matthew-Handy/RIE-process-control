"""D_03: threshold sweep (z = 3, 5, 8) for the trend-deviation rule, and start-up excursions. Reuses D_02 definitions. Output: tables_D/D_trend_rule_threshold_sweep.csv. Run: python D_03_threshold_sweep.py"""
import numpy as np, pandas as pd, sys
sys.argv=['x']
src=open(r"C:/Users/lingtg/Desktop/NE490 RIE/2026_Winter_Directed_Study/analysis/2026-12-02_session1/scripts_D/D_02_endpoint_candidates.py",encoding='utf-8').read()
src=src.split("rows, lev_rows")[0]
exec(src)
out=[]
for name in ["(703.4+685.3)/(706.9+750.6)","703.4/750.6","685.3/750.6","703.4/706.9","387.2/420.0","387.2/336.9","703.4","439.4/420.0","387.2","706.9/750.6 (control)"]:
    x=S[name]; step=m(x,226,256)-m(x,158,188); sgn=np.sign(step); x5=trailing_mean(x,10)
    z=np.full(len(t),np.nan)
    for i in range(len(t)):
        if t[i]<75: continue
        w=(t>=t[i]-70)&(t<t[i]-10); q=np.polyfit(t[w],x[w],1)
        sd=np.std(x[w]-np.polyval(q,t[w]))/np.sqrt(10)*2.0
        z[i]=sgn*(x5[i]-np.polyval(q,t[i]-2.25))/sd
    r=dict(series=name)
    for h in [3,5,8]:
        c=t[(t>=75)&(z>h)]
        r[f"z>{h}: first"]=c[0] if len(c) else np.nan
        r[f"z>{h}: n_null_samples"]=int(np.sum((z>h)&(((t>=75)&(t<185))|((t>=300)&(t<=828)))))
    # startup level excursions relative to pre level
    pre=m(x,158,188); r["startup_5_185_min_pct"]=round(float(np.min(x5[(t>=10)&(t<185)]-pre)),1); r["startup_5_185_max_pct"]=round(float(np.max(x5[(t>=10)&(t<185)]-pre)),1)
    r["level_60s_vs_pre_pct"]=round(m(x,55,65)-pre,1); r["level_end_vs_post_pct"]=round(m(x,800,828)-m(x,226,256),1)
    out.append(r)
o=pd.DataFrame(out); pd.set_option('display.width',250); print(o.to_string())
o.to_csv(r"C:/Users/lingtg/Desktop/NE490 RIE/2026_Winter_Directed_Study/analysis/2026-12-02_session1/tables_D/D_trend_rule_threshold_sweep.csv",index=False)
