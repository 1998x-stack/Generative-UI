import copy,hashlib,importlib.util,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
spec=importlib.util.spec_from_file_location('selection',ROOT/'scripts/select-design.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class SelectionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);(self.root/'screenshots').mkdir();self.report={'source_sha256':'test','candidates':[]}
        for v in ('flow','focus'):
            h=self.root/f'{v}.html';h.write_text(v);self.report['candidates'].append(dict(variant=v,html=h.name,html_sha256=hashlib.sha256(h.read_bytes()).hexdigest(),content_gate=True,browser_gate='passed'))
            for w in (360,1280):
                for t in ('light','dark'):(self.root/'screenshots'/f'{v}-{w}-{t}.png').touch()
        self.r=m.template(self.report);self.r['reviewer']='test fixture'
        for r in self.r['reviews']:
            for x in r['ratings'].values():x.update(score=4,evidence='test fixture, not real review')
    def tearDown(self):self.tmp.cleanup()
    def test_tie(self):self.assertEqual(m.select(self.report,self.r,self.root)['status'],'tie_needs_review')
    def test_rank(self):self.r['reviews'][1]['ratings']['hierarchy']['score']=5;self.assertEqual(m.select(self.report,self.r,self.root)['selection'],'focus')
    def test_veto(self):self.r['reviews'][1]['veto']=['test'];self.assertEqual(m.select(self.report,self.r,self.root)['selection'],'flow')
    def test_missing_review(self):self.r['reviews'].pop();self.assertRaises(ValueError,m.select,self.report,self.r,self.root)
    def test_missing_evidence(self):self.r['reviews'][0]['screenshots'].pop();self.assertRaises(ValueError,m.select,self.report,self.r,self.root)
    def test_stale_html(self):(self.root/'flow.html').write_text('changed');self.assertRaises(ValueError,m.select,self.report,self.r,self.root)
    def test_invalid_rating(self):self.r['reviews'][0]['ratings']['hierarchy']['score']=True;self.assertRaises(ValueError,m.select,self.report,self.r,self.root)
