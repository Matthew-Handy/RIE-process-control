"""Offline audit only. Python 3.10+, numpy and pandas. Never connects to equipment."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd

def graph(f):
    df=pd.read_csv(f,sep='\t',dtype=str,keep_default_na=False)
    out={}
    for j in range(0,len(df.columns)-1,2):
        name=df.columns[j].split(' - ')[1]
        x,y=df.iloc[:,j],df.iloc[:,j+1]
        sel=(x!='') & (y!='')
        out[name]=pd.Series([float(v.split()[0]) for v in y[sel]],
                            index=pd.to_datetime('2026-12-09 '+x[sel]))
    return out

def read(f,t0,end):
    d=pd.read_csv(f)
    t=pd.Timestamp('1899-12-30')+pd.to_timedelta(d.pop("Timestamp [Days]"),unit='D')
    d.index=(t-t0).dt.total_seconds()
    assert d.index.is_monotonic_increasing and d.index.is_unique
    r=d[(d.index>=0)&(d.index<end)].copy()
    r.columns=[x.split('[')[-1].split()[0] for x in r.columns]
    assert all(list(r.columns).count(k)==1 for k in ('703.4','706.9','685.3','750.6','387.2','336.9'))
    if not len(r) or end-r.index[-1]>2: raise ValueError('run coverage incomplete')
    return r

def signals(r):
    return pd.DataFrame({a+'/'+b:r[a]/r[b].where(r[b]>0) for a,b in
                      [('703.4','706.9'),('685.3','750.6'),('387.2','336.9')]})

def window(r,a,b):
    return r[(r.index>=a)&(r.index<b)]

def trip(s,limit,arm=60,hold=5):
    start=last=None
    for t,val in s.items():
        if t<arm: continue
        if last is not None and t-last>2: start=None
        last=t
        if not (0<val<limit): start=None
        elif start is None: start=t
        if start is not None and t-start>=hold: return round(t,2)
    return None

def replay(r,absolute=None):
    if len(r)<2: raise ValueError('insufficient data')
    check=r[['703.4','706.9']]
    if (r.index[0]>2 or np.diff(r.index).max()>2 or not np.isfinite(check).all().all()
        or (check<=0).any().any() or (check.diff().eq(0).all(axis=1).rolling(3).sum()>=3).any()):
        raise ValueError('unscorable primary pair: late, gaps, invalid or repeated data')
    s=signals(r)
    print('disk samples',len(r),'median/max step s',np.round([np.median(np.diff(r.index)),max(np.diff(r.index))],3))
    for a,b in [(30,60),(60,90),(90,120),(158,188),(226,256)]:
        if a<r.index.max(): print(a,b,'median ratios',window(s,a,b).median().round(4).to_list())
    x=s.iloc[:,0]
    base=window(x,30,60)
    if len(base)<18 or not np.isfinite(base).all() or min(base)<=0: raise ValueError('invalid baseline')
    threshold=base.median()*.9
    print('relative cutoff',round(threshold,5),'5s confirmation',trip(x,threshold),
          '8/10/12% sweep',[trip(x,k*base.median()) for k in (.92,.9,.88)])
    for a,b in [(30,60),(45,60),(50,60)]:
        print('baseline sensitivity',a,b,trip(x,.9*window(x,a,b).median()))
    if absolute is not None: print('S1 fixed cutoff on this run',trip(x,absolute))
    # Negative challenge. Change the clock origin only, no new wafer.
    if max(r.index)>600:
        print('late rearm 300-330 baseline, arm 330',trip(x,.9*window(x,300,330).median(),330))
    # Research comparator. Uses earlier values only, no interpolation.
    local=x/pd.Series([window(x,t-45,t-15).median() if t>=60 else np.nan for t in x.index], index=x.index)
    print('lagged median 8/10/12% sweep',[trip(local,k) for k in (.92,.90,.88)],'late after 330',trip(local,.9,330))
    if max(r.index)>256:
        print('pre/post %',((window(s,226,256).median()/window(s,158,188).median()-1)*100).round(2).to_list())
    return threshold

def report(study):
    root=study.parent
    a,b=root/'Session 1 12-2-26',root/'Session 2'
    d=pd.read_csv(next(a.glob('DATA*.csv')),encoding='cp1252',skiprows=2,low_memory=False)
    d.index=pd.to_datetime(d.Timestamp)
    icp=d[d['RF1 output enable flag']==True]
    t1=icp.index[0]
    print('S1 first RF1, first RF2, first subsequent RF1 false',t1,d[d['RF2 output enable flag']==True].index[0],d.index[d.index>icp.index[-1]][0])
    x=(icp.index-t1).total_seconds().to_numpy()
    p=icp['PRES2 Pressure [Torr]'].to_numpy()*1000
    y=icp['MFC04 flow measurement [sccm]'].to_numpy()
    I=np.cumsum((10-p)*np.diff(x,prepend=0)/60)
    for label,z in [('elapsed',x),('integral',I)]:
        tr=x<x[-1]/2
        coeff=np.polyfit(z[tr],y[tr],1)
        print('S1 train first half',label,'slope/intercept',coeff.round(5),'second half RMSE sccm',round(np.mean((np.polyval(coeff,z[~tr])-y[~tr])**2)**.5,4))
    print('time vs integral correlation',round(np.corrcoef(x,I)[0,1],6))
    print('S1 RF forward vs set mismatches, reflected unique')
    for i in [1,2]:
        print(i,(icp[f'RF{i} forward power in Watts [W]']!=icp[f'RF{i} power setpoint in Watts [W]']).sum(),icp[f'RF{i} reflected power in Watts [W]'].nunique())
    g={}
    for f in b.glob('*.txt'): g.update(graph(f))
    t2=g['RF1 forward power in Watts'].index[0]
    for k,v in g.items():
        if 'forward' in k: print(k,len(v),v.index.min(),v.index.max(),v.unique())
        if 'OES' in k and v.empty: print('empty',k)
    for k in ['Process Pressure','MFC04 flow measurement','MFC01 flow measurement']:
        v=g[k].groupby(level=0).mean()
        v.index=(v.index-t2).total_seconds()
        z=icp['PRES2 Pressure [Torr]']*1000 if 'Pressure' in k else icp[k+' [sccm]']
        z=z.copy()
        z.index=x
        for name,w in [('S1 full',z),('S1',window(z,0,120)),('S2',window(v,0,120)*(1000 if 'Pressure' in k else 1))]:
            print(k,name,len(w),'mean sd min max',w.agg(['mean','std','min','max']).round(4).to_list())
    v=g['Vacuum Pressure'].groupby(level=0).mean()
    v=v.loc['2026-12-09 11:30:30':'2026-12-09 11:31:20']
    print('PRES1 rise Torr/s',np.polyfit((v.index-v.index[0]).total_seconds(),v,1)[0])
    print('ratios in order 703.4/706.9, 685.3/750.6, 387.2/336.9')
    print('S1')
    lim=replay(read(next(a.glob('OES*.csv')),t1,829))
    print('S2')
    replay(read(next(b.glob('OES*.csv')),t2,120),lim)
    m=pd.read_csv(next((study/'data').glob('*before_after*.csv')))
    assert np.allclose(m.before_nm-m.after_nm,m.removed_nm)
    for label,h in [('plan',m.iloc[[0,1,4,5,7]]),('all',m),('omit 9',m.iloc[:8])]:
        print(label,'before after removed rate',np.round([h.before_nm.mean(),h.after_nm.mean(),h.removed_nm.mean(),h.removed_nm.mean()/2],3))
    print('W2 local predictions s',(120*m.after_nm/m.removed_nm).round(2).to_list())
    print('W2 pooled predictions s',(120*m.after_nm/m.removed_nm.mean()).round(2).to_list())

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--study',type=Path,default=Path(__file__).resolve().parents[2])
    ap.add_argument('--new',type=Path,help='OES Capture CSV for one additional run')
    ap.add_argument('--on',help='tool PC YYYY-MM-DD HH:MM:SS.s')
    ap.add_argument('--seconds',type=float,help='verified analysis duration excluding shutdown')
    args=ap.parse_args()
    if args.new:
        if not args.on or not args.seconds: ap.error('--new needs --on and --seconds')
        replay(read(args.new,pd.Timestamp(args.on),args.seconds))
    else: report(args.study)

