import copy,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT/'scripts'),str(ROOT)]
from critic_core import *
from design_memory import inside,verified_attempt
from visual_adapter import manifest,select
from validate import load

def diagnostics(small=0,overlap=0):
    d={k:0 for k in CODES};d.update(SVG_SMALL=small,SVG_OVERLAP=overlap);return {'counts':d,'by_case':{'360-light':d.copy()},'penalty':[d[k] for k in CODES]}
class CriticTests(unittest.TestCase):
    def test_improvement(self):self.assertTrue(improvement(diagnostics(3),diagnostics(1)))
    def test_no_progress(self):self.assertFalse(improvement(diagnostics(2),diagnostics(2)))
    def test_regression(self):self.assertFalse(improvement(diagnostics(3),diagnostics(0,1)))
    def test_viewport_regression(self):
        a=diagnostics(3);b=diagnostics(1);b['by_case']['360-light']['SVG_SMALL']=4;self.assertFalse(improvement(a,b))
    def test_patch_content(self):
        d=load(ROOT/'examples/specs/interactive-math.json');html=render(d);self.assertEqual(fingerprint(html),fingerprint(patch(html,'math-label-plus')));self.assertRaises(ValueError,patch,html,'arbitrary')
    def test_static_fails_closed(self):
        with tempfile.TemporaryDirectory() as t:
            r=run(load(ROOT/'examples/specs/interactive-math.json'),Path(t)/'new',browser=False);self.assertIsNone(r['selection']);self.assertEqual(r['mode'],'static_only');self.assertTrue(all(c['diagnostics'] is None for c in r['candidates']));self.assertEqual(r['visual_review'],'not_performed');self.assertEqual(manifest(Path(t)/'new/report.json')['reviews'],[])
    def test_choose(self):
        c=[{'variant':'flow','content_gate':True,'browser_gate':'passed','diagnostics':diagnostics(0)},{'variant':'focus','content_gate':True,'browser_gate':'passed','diagnostics':diagnostics(2)}];self.assertEqual(choose(c,'overview'),'flow');c[0]['browser_gate']='failed';self.assertEqual(choose(c,'overview'),'focus');c[1]['browser_gate']='error';self.assertIsNone(choose(c,'overview'))
    def test_memory_scope(self):
        c={'mode':'embed'};r=[{'id':'a','status':'approved','context':c,'recipe':'math-label-plus'},{'id':'b','status':'revoked','context':c,'recipe':'math-label-plus'},{'id':'c','status':'approved','context':c,'recipe':'unsafe'}];self.assertEqual([e['id'] for e in memory_match(r,c)],['a']);self.assertEqual(memory_match(r,{'mode':'page'}),[])
    def test_path_escape(self):
        with tempfile.TemporaryDirectory() as t:self.assertRaises(ValueError,inside,Path(t),'../escape')
    def test_missing_matrix(self):
        with tempfile.TemporaryDirectory() as t:self.assertRaises(ValueError,check_rows,[],Path(t)/'a.html',Path(t))
    def test_stale_evidence(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);p=root/'x.html';p.write_text('x');rows=[]
            for w in (360,768,1280):
                for theme in ('light','dark'):
                    s=root/f'x-{w}-{theme}.png';s.write_bytes(b'fixture');rows.append(dict(file=p.name,width=w,theme=theme,html_sha256=sha(p),screenshot=s.name,screenshot_sha256=sha(s),passed=True))
            self.assertEqual(check_rows(rows,p,root),'passed');s.write_bytes(b'tampered');self.assertRaises(ValueError,check_rows,rows,p,root)
    def test_run_dir_no_overwrite(self):
        with tempfile.TemporaryDirectory() as t:self.assertRaises(FileExistsError,run,load(ROOT/'examples/specs/interactive-math.json'),t,browser=False)
if __name__=='__main__':unittest.main()
