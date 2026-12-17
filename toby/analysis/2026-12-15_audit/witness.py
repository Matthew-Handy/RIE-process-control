"""Offline upper/lower bounds in nm. No hardware IO. Python 3.10+.
python witness.py witness.csv --residual-nm 2 --loss-nm 10
Limits in the command above are invented examples, not recommended specifications.
"""
import csv, argparse, math, sys
fields=('H1','H0','T0','R','P','blank')
def assess(row,residual,loss):
    if row['quality']!='verified':
        return 'UNRESOLVED',None
    v={k:float(row[k]) for k in fields}
    u={k:float(row['u_'+k]) for k in fields}
    if not all(math.isfinite(a) for a in [*v.values(),*u.values()]) or min(u.values())<0:
        raise ValueError('nonfinite value or negative uncertainty')
    if min(v['R'],v['T0'])<0 or v['R']>v['T0']+u['T0']+u['R']:
        raise ValueError('check oxide readings')
    d=v['H1']-v['H0']-v['T0']+v['R']+v['P']-v['blank']
    delta=sum(u.values())
    lo,hi=d-delta,d+delta
    rlo,rhi=max(0,v['R']-u['R']),v['R']+u['R']
    if hi<0 or (rlo>0 and lo>0):
        status='CHECK MODEL'
    elif lo>loss or rlo>residual:
        status='FAIL'
    elif hi<=loss and rhi<=residual:
        status='WITHIN'
    else: status='UNRESOLVED'
    return status,(d,lo,hi,rlo,rhi)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('file')
    ap.add_argument('--residual-nm',type=float,required=True)
    ap.add_argument('--loss-nm',type=float,required=True)
    args=ap.parse_args()
    if not all(math.isfinite(n) and n>=0 for n in (args.residual_nm,args.loss_nm)):
        ap.error('limits must be finite and nonnegative')
    seen=set()
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['run','site','status','apparent_nm','lower_nm','upper_nm','residual_low_nm','residual_high_nm'])
    with open(args.file,encoding='utf-8-sig',newline='') as f:
        for row in csv.DictReader(f):
            key=(row['run'].strip(),row['site'].strip())
            if not all(key) or key in seen: raise ValueError('missing or duplicate run/site '+str(key))
            seen.add(key)
            status,n=assess(row,args.residual_nm,args.loss_nm)
            out.writerow([*key,status,*([round(x,5) for x in n] if n else ['']*5)])
    if not seen: raise ValueError('no sites supplied')
    print('Site results only. Verify all required sites, masks, calibration, registration and bias separately.',file=sys.stderr)
if __name__=='__main__': main()

