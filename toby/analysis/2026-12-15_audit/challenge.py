"""Offline S1/S2 stress tests. Run from the audit directory with Python, numpy, pandas."""
import pandas as pd
import numpy as np
import sys, os
from pathlib import Path
study=Path(os.environ.get('STUDY',Path(__file__).resolve().parents[2]))
sys.path.insert(0,str(study/'analysis'/'2026-12-15_audit'))
from optical_check import describe
from replay import read,window,signals,trip,graph
root=study.parent
a,b=root/'Session 1 12-2-26',root/'Session 2'
t1,t2=pd.Timestamp('2026-12-02 11:32:01.7'),pd.Timestamp('2026-12-09 11:41:47')
s1=read(next(a.glob('OES*.csv')),t1,829)
s2=read(next(b.glob('OES*.csv')),t2,120)
def calls(x):
    x=x[x.index>=0]
    local=pd.Series([window(x,t-45,t-15).median() if t>=60 else np.nan for t in x.index],index=x.index)
    return trip(x,.90*window(x,30,60).median()),trip(x/local,.90)
def native(d,err=0):
    # illustrative stateless expression, offline only. Opposing ratio gain errors.
    r=signals(d)
    ok=((1-err)*r.iloc[:,0]<.645)&((1+err)*r.iloc[:,2]>.76)
    return trip(pd.Series(np.where(ok,.5,1.),index=d.index),.9)
def contrast(d):
    # Candidate C, offline only. Interpret only after validation of both channels.
    x=d[['703.4','387.2']]
    if not np.isfinite(x).all().all() or (x<=0).any().any() or x.index[0]>2 or np.diff(x.index).max()>2 or (x.diff().eq(0).all(axis=1).rolling(3).sum()>=3).any():
        raise ValueError('invalid contrast inputs')
    return x.iloc[:,0]/x.iloc[:,1]
def report():
    for name,d in [('S1',s1),('S2',s2)]:
        z=window(d,60,120);x=signals(z).iloc[:,0]
        print(name,'60-120 medians',z[['703.4','706.9','685.3','750.6','387.2','336.9']].median().round(3).to_list())
        print('ratio median, successive-difference variation %',round(x.median(),5),round(np.std(np.diff(x))/np.sqrt(2)/x.median()*100,3))
        y=contrast(d)
        print('C 703/387 threshold .22, -10%, nominal, +10% ratio scaling', [trip(y*k,.22) for k in [.9,1,1.1]])
        print('max 420',d['420.0'].max(),'primary & rolling calls',calls(signals(d).iloc[:,0]))
        print('stateless calls, ratio error -5%,0,+5%,+10%', [native(d,e) for e in [-.05,0,.05,.10]])
    print('S2 451 reference comparison. S1 row 9 was 179.8 nm.')
    describe(s2,120)
    print('S1 threshold starts, completed calls')
    x=signals(s1).iloc[:,0]
    for q in [.94,.92,.90,.88]:
        print(q,[trip(x,q*window(x,30,60).median(),60,hold) for hold in [0,3,5]])
    g=graph(next(b.glob('pressure*')))['Process Pressure'].groupby(level=0).mean()*1000
    g.index=(g.index-t2).total_seconds()
    print('S2 pressure last 10 gas, first 10 RF, 30-60, 90-120', [round(float(window(g,i,j).mean()),4) for i,j in [(-10,0),(0,10),(30,60),(90,120)]])
    print('Synthetic ramp injected only into S2 703.4 counts from t=65s. S2 ends at 120s.')
    for dur in [15,30,45]:
        for depth in [.10,.15,.20,.25]:
            d=s2.copy()
            d['703.4']*=1-depth*np.clip((d.index-65)/dur,0,1)
            print(dur,depth,calls(signals(d).iloc[:,0]))
    print('C injected 25s ramps start, 703 drop, 387 rise, trigger')
    for t in [65,85]:
        for down,up in [(.2,.6),(.2,.3),(.15,.5)]:
            r=np.clip((s2.index-t)/25,0,1)
            print(t,down,up,trip(contrast(s2)*(1-down*r)/(1+up*r),.22))
    print('S1 trend subsampling, seconds after DATALOG RF1 enable')
    raw=pd.read_csv(next(a.glob('*trend.txt')),sep='\t')
    idx=(pd.to_datetime('2026-12-02 '+raw.iloc[:,0])-t1).dt.total_seconds()
    x=pd.Series((raw['Intensity (Counts) - F 1 emission']/raw['Intensity (Counts) - Ar']).values,index=idx)
    x=window(x,0,829)
    for step in [1,2,3]:
        print(step,'x0.5s',[calls(x.iloc[i::step]) for i in range(step)])
    print('Projected seconds at nominal 120 s RF; unrounded local crossings, slower by 20% and faster by 20%')
    m=pd.read_csv(next((study/'data').glob('*before_after*.csv')))
    for factor in [1,.8,1.2]:
        ts=120*m.after_nm/m.removed_nm/factor
        print(factor,np.round([ts.min(),ts.max(),ts.max()-ts.min(),270-ts.min(),270-ts.max()],2))
if __name__=='__main__':
    if len(sys.argv)==1:
        report()
    else:
        if len(sys.argv)!=4: raise SystemExit('challenge.py OES.csv "YYYY-MM-DD HH:MM:SS.s" duration_s')
        d=read(Path(sys.argv[1]),pd.Timestamp(sys.argv[2]),float(sys.argv[3]))
        from replay import replay
        replay(d)
        print('C confirmation seconds',trip(contrast(d),.22))
        describe(d,float(sys.argv[3]))


