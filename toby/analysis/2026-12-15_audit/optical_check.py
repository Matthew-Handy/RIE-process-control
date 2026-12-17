"""Exploratory OES disk-log comparison. No decisions, thresholds for control, or hardware IO."""
import numpy as np

# Half-open intervals on the same RF1 clock as replay.py. Use only complete windows.
WINDOWS = [(30,60),(60,90),(90,120),(120,150),(150,180),(188,226),(226,256)]
BANDS = ['451.0','420.0','750.6']

def compare(data, duration):
    """Return fixed-window medians and percent changes from 30-60 s."""
    if any(list(data.columns).count(k)!=1 for k in BANDS):
        raise ValueError('required 451.0, 420.0 or 750.6 nm window absent or ambiguous')
    d=data[BANDS]
    if not d.index.is_monotonic_increasing or not d.index.is_unique:
        raise ValueError('invalid timestamp order')
    rows=[]
    for a,b in WINDOWS:
        if b>duration:
            continue
        w=d[(d.index>=a)&(d.index<b)]
        if (len(w)<(b-a)*.6 or w.index[0]-a>2 or b-w.index[-1]>2
            or np.diff(w.index).max()>2):
            raise ValueError(f'incomplete disk coverage in [{a},{b})')
        if (not np.isfinite(w).all().all() or (w<=0).any().any()
            or (w>=65535).any().any() or (w.diff().eq(0).rolling(3).sum()>=3).any().any()):
            raise ValueError(f'invalid, at digital ceiling or repeated signal in [{a},{b})')
        values=np.array([*w.median(),(w['451.0']/w['420.0']).median(),
                         (w['451.0']/w['750.6']).median()])
        if not rows:
            base=values
        rows.append((a,b,len(w),values,100*(values/base-1)))
    if not rows:
        raise ValueError('no complete baseline')
    return rows

def describe(data, duration):
    print('Exploratory only. Confirm pixel saturation status, settings and map separately.')
    try:
        rows=compare(data,duration)
    except ValueError as err:
        print('451 comparison unavailable:',err)
        return
    print('Seconds n   raw451   raw420   raw750.6   451/420   451/750.6    % change from first window in same order')
    for a,b,n,v,change in rows:
        print(f'{a:3}-{b:3} {n:2}  {v[0]:8.2f} {v[1]:8.2f} {v[2]:8.2f}  {v[3]:.5f}    {v[4]:.5f}     '+
              ' '.join(f'{m:+.2f}' for m in change))
    print('Windows beyond verified pre-shutdown coverage omitted. No endpoint inferred.')

