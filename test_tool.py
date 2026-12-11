# Created and owned by Shoukhin.
import unittest
from tool import evaluate
def q(r,j,i="q"):return dict(id=i,ranked=r,judgments=j)
def run(*queries,k=3):return evaluate(dict(k=k,queries=list(queries)))
class Tests(unittest.TestCase):
    def test_perfect(self):
        x=run(q(["a","b"],{"a":3,"b":1}),k=2)["queries"][0]
        self.assertEqual((x["precision"],x["recall"],x["reciprocal_rank"],x["ndcg"]),(1,1,1,1))
    def test_missing_slots(self):self.assertEqual(run(q(["a"],{"a":1}))["macro"]["precision"],1/3)
    def test_reciprocal(self):self.assertEqual(run(q(["x","a"],{"a":2}))["macro"]["reciprocal_rank"],.5)
    def test_unjudged(self):self.assertEqual(run(q(["x","a"],{"a":0}))["queries"][0]["unjudged"],1)
    def test_cutoff(self):self.assertEqual(run(q(["x","a"],{"a":2}),k=1)["macro"]["recall"],0)
    def test_grading(self):self.assertLess(run(q(["b","a"],{"a":3,"b":1}),k=2)["macro"]["ndcg"],1)
    def test_none(self):
        r=run(q([],{}));self.assertIsNone(r["macro"]["recall"]);self.assertIsNone(r["macro"]["ndcg"])
    def test_macro(self):
        r=run(q(["a"],{"a":1},"a"),q([],{},"b"),k=1);self.assertEqual(r["macro"]["recall"],1);self.assertEqual(r["macro"]["precision"],.5)
    def test_invalid(self):
        for x in (q(["a","a"],{"a":1}),q([],{"a":True}),q([],{"a":6}),q([],{"":1})):
            with self.assertRaises(ValueError):run(x)
        with self.assertRaises(ValueError):run(q([],{}),k=0)
