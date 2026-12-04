import copy,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT/'scripts'),str(ROOT)]
from render import render,available_variants,eligible_pairs
from validate import load
from compete import compete,fingerprint,rank_candidates,browser_status,canonical_hash

class CompetitionTests(unittest.TestCase):
    def doc(self,name='research-report'):return load(ROOT/'examples/specs'/f'{name}.json')
    def test_all_variants_preserve_content(self):
        for f in (ROOT/'examples/specs').glob('*.json'):
            d=load(f);before=copy.deepcopy(d);base=fingerprint(render(d))
            for v in available_variants(d):
                with self.subTest(file=f.stem,variant=v):self.assertEqual(base,fingerprint(render(d,v)))
            self.assertEqual(d,before)
    def test_spread_pair(self):
        d=self.doc();self.assertEqual(eligible_pairs(d),[(2,3)]);self.assertIn('class="pair"',render(d,'spread'))
    def test_embed_no_rail_or_spread(self):
        d=self.doc('interactive-math');self.assertEqual(available_variants(d),['flow','focus','studio']);self.assertRaises(ValueError,render,d,'rail')
    def test_studio_eligibility(self):self.assertNotIn('studio',available_variants(self.doc()))
    def test_unknown_variant_rejected(self):self.assertRaises(ValueError,render,self.doc(),'evil"')
    def test_unverified_no_winner(self):
        with tempfile.TemporaryDirectory() as t:
            r=compete(self.doc(),t);self.assertIsNone(r['policy_preference']);self.assertTrue((Path(t)/'index.html').exists());self.assertTrue(all(c['content_gate'] for c in r['candidates']))
    def test_rank_and_fail_closed(self):
        cs=[dict(variant=v,content_gate=True,browser_gate='passed') for v in ('flow','spread','rail')];self.assertEqual(rank_candidates(cs,'compare'),['spread','flow','rail']);self.assertEqual(rank_candidates(cs,'compare',True)[0],'flow');cs[1]['content_gate']=False;self.assertEqual(rank_candidates(cs,'compare')[0],'flow');cs[0]['browser_gate']='failed';self.assertEqual(rank_candidates(cs,'compare'),['rail'])
    def test_incomplete_browser_coverage(self):
        rs=[dict(width=w,theme=t,passed=True) for w in (360,768,1280) for t in ('light','dark')];self.assertEqual(browser_status(rs),'passed');self.assertEqual(browser_status(rs[:-1]),'failed');self.assertEqual(browser_status(rs+rs[:1]),'failed');rs[0]['passed']=False;self.assertEqual(browser_status(rs),'failed')
    def test_digest_stable(self):
        d=self.doc();self.assertEqual(canonical_hash(d),canonical_hash(dict(reversed(list(d.items())))));d['title']+='!';self.assertNotEqual(canonical_hash(d),canonical_hash(self.doc()))
    def test_inapplicable_spread_large_chart(self):
        d=self.doc();d['sections'][2]['labels']=[str(i) for i in range(9)];d['sections'][2]['series'][0]['values']=list(range(9));self.assertNotIn('spread',available_variants(d))

if __name__=='__main__':unittest.main()
