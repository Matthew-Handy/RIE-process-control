import unittest
import challenge as c
from optical_check import compare
from paired_steps import paired

class Comparisons(unittest.TestCase):
    def test_reference_data(self):
        with self.assertRaises(ValueError):
            compare(c.s1,829)
        z=compare(c.s2,120)
        self.assertEqual([k[2] for k in z],[20,20,20])
        self.assertAlmostEqual(z[0][3][3],.398451593,7)
        self.assertAlmostEqual(z[-1][3][3],.395820927,7)
        self.assertEqual(list(z[-1][4].round(2)),[-27.1,-26.55,-9.64,-.66,-19.07])
        self.assertEqual(len(compare(c.s2,119)),2)
    def test_quality(self):
        for value in [0,float('nan'),65535]:
            d=c.s2.copy()
            d.loc[d.index[40],'420.0']=value
            with self.assertRaises(ValueError):
                compare(d,120)
        with self.assertRaises(ValueError):
            compare(c.s2.drop(c.s2.index[40:43]),120)
        d=c.s2.copy()
        d.loc[d.index[22:27],'451.0']=10000
        with self.assertRaises(ValueError):
            compare(d,120)
    def test_bounds(self):
        r=dict(H1=175,H0=2,T0=168,P=1,R=0,blank=0,H2=8,Si0=1,blank2=1)
        r.update({'u_'+k:0.5 for k in list(r)})
        r.update(quality='verified',pair_quality='verified')
        self.assertEqual(paired(r),('OVERLAP',(6,3,9,6,4.5,7.5,0,-4.5,4.5)))
        r['H2']=21
        self.assertEqual(paired(r)[0],'DISAGREE')
        r['H2']=-3
        self.assertEqual(paired(r)[0],'CHECK MODEL')
        r['u_H2']=-1
        with self.assertRaises(ValueError):
            paired(r)
        r['pair_quality']='pending'
        self.assertEqual(paired(r),('UNRESOLVED',None))
if __name__=='__main__': unittest.main()

