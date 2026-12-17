"""Optional measurement cross-check. python paired_steps.py paired_steps.csv
Does not assign a wafer pass, infer exposure from a trigger or authorize a strip.
"""
import csv
import math
import sys
from witness import assess

EXTRA=['H2','Si0','blank2']

def paired(r):
    if r['quality']!='verified' or r['pair_quality']!='verified':
        return 'UNRESOLVED', None
    # Use the original site's checks and bounds without imposing a process limit.
    status,(a,lo,hi,_,_)=assess(r,math.inf,math.inf)
    vals=[float(r[k]) for k in EXTRA]
    widths=[float(r['u_'+k]) for k in EXTRA]
    if not all(map(math.isfinite,vals+widths)) or min(widths)<0:
        raise ValueError('check H2, Si0, blank2 and their nonnegative bounds')
    b=vals[0]-vals[1]-vals[2]
    lower,upper=b-sum(widths),b+sum(widths)
    if status=='CHECK MODEL' or upper<0 or (lower>0 and float(r['R'])>float(r['u_R'])):
        verdict='CHECK MODEL'
    elif upper<lo or hi<lower:
        verdict='DISAGREE'
    else:
        verdict='OVERLAP'
    # Conservative difference bound. Shared errors preclude independent replication.
    return verdict,(a,lo,hi,b,lower,upper,b-a,lower-hi,upper-lo)

def main(path):
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('run site comparison A A_low A_high B B_low B_high B_minus_A diff_low diff_high'.split())
    seen=set()
    with open(path,encoding='utf-8-sig',newline='') as f:
        for r in csv.DictReader(f):
            key=r['run'].strip(),r['site'].strip()
            if not all(key) or key in seen:
                raise ValueError('missing/duplicate site '+str(key))
            seen.add(key)
            status,v=paired(r)
            out.writerow([*key,status,*([round(x,5) for x in v] if v else ['']*9)])
    if not seen:
        raise ValueError('empty site list')

if __name__=='__main__':
    if len(sys.argv)!=2:
        raise SystemExit('python paired_steps.py paired_steps.csv')
    main(sys.argv[1])

