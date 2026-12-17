import unittest
import witness,challenge as c
class Tests(unittest.TestCase):
    def test_runs(self):
        self.assertEqual(c.calls(c.signals(c.s1).iloc[:,0]),(207.82,207.82))
        self.assertEqual(c.calls(c.signals(c.s2).iloc[:,0]),(None,None))
        self.assertEqual(c.trip(c.contrast(c.s1),.22),212.32)
        self.assertIsNone(c.trip(c.contrast(c.s2),.22))
    def test_invalid(self):
        d=c.s2.copy()
        d.loc[d.index[55],'387.2']=0
        with self.assertRaises(ValueError):c.contrast(d)
    def test_shift(self):
        d=c.s2.copy()
        d['703.4']*=1-.15*c.np.clip((d.index-65)/30,0,1)
        self.assertEqual(c.calls(c.signals(d).iloc[:,0]),(None,None))
    def test_step(self):
        r=dict(zip(witness.fields,[175,2,168,0,1,0]))
        r.update({'u_'+k:1 for k in witness.fields})
        r['u_R']=0
        r['quality']='verified'
        self.assertEqual(witness.assess(r,2,10),('UNRESOLVED',(6,1,11,0,0)))
        self.assertEqual(witness.assess(r,2,11)[0],'WITHIN')
        self.assertEqual(witness.assess(r,2,0)[0],'FAIL')
        r['blank']=20
        self.assertEqual(witness.assess(r,2,10)[0],'CHECK MODEL')
        r['u_P']=-1
        with self.assertRaises(ValueError):witness.assess(r,2,10)
        r['quality']='pending'
        self.assertEqual(witness.assess(r,2,10)[0],'UNRESOLVED')
if __name__=='__main__': unittest.main()
