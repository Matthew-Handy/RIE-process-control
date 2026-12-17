"""Offline regression and invalid-input checks. Run python -m unittest test_replay."""
import unittest
import contextlib
import io
import numpy as np
import pandas as pd
import replay

class ReplayTests(unittest.TestCase):
    def test_short_crossing(self):
        self.assertIsNone(replay.trip(pd.Series([.8]*4,index=[60,61.5,63,64.5]),.9))

    def test_break_resets(self):
        x=pd.Series([.8,.8,1,.8,.8,.8,.8,.8],index=np.arange(60,72,1.5))
        self.assertEqual(replay.trip(x,.9),70.5)

    def test_missing_interval(self):
        self.assertIsNone(replay.trip(pd.Series([.8]*5,index=[60,61,65,66,67]),.9))

    def test_early(self):
        self.assertIsNone(replay.trip(pd.Series([.1]*50,index=range(50)),.9))

    def test_invalid(self):
        t=np.arange(0,120,1.5)
        data=pd.DataFrame({k:200+t for k in ['703.4','706.9','685.3','750.6','387.2','336.9']},index=t)
        for v in (0,-1,np.nan,np.inf):
            d=data.copy()
            d.loc[81,'706.9']=v
            with self.assertRaises(ValueError): replay.replay(d)
        for v in (100,900):
            d=data.copy()
            d.loc[81:90,['703.4','706.9']]=[v,300]
            with self.assertRaises(ValueError): replay.replay(d)

    def test_copied_winter_data(self):
        from pathlib import Path
        import os
        study=Path(os.environ['STUDY']) if 'STUDY' in os.environ else Path(__file__).resolve().parents[2]
        out=io.StringIO()
        with contextlib.redirect_stdout(out): replay.report(study)
        for s in ('S1 fixed cutoff on this run 66.52','5s confirmation 207.82','5s confirmation None','arm 330 584.32'):
            self.assertIn(s,out.getvalue())

if __name__=='__main__': unittest.main()

