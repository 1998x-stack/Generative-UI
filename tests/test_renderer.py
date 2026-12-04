import copy,json,sys,unittest,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT/'scripts'),str(ROOT)]
from validate import validate,load
from render import render

class RendererTests(unittest.TestCase):
    def spec(self,n='research-report'):return load(ROOT/'examples/specs'/f'{n}.json')
    def invalid(self,doc):self.assertRaises(ValueError,validate,doc)
    def test_examples(self):
        for file in (ROOT/'examples/specs').glob('*.json'):
            with self.subTest(file=file.name):
                html=render(load(file));self.assertIn('<!doctype html>',html);self.assertEqual(html,(ROOT/'examples'/f'{file.stem}.html').read_text())
    def test_script_escape(self):
        d=self.spec();d['title']='</title><script>alert(1)</script>';d['sections'][0]['body']='<img src=x onerror=alert(1)>'
        html=render(d);self.assertNotIn('<script>alert(1)</script>',html);self.assertIn('&lt;img src=x onerror=alert(1)&gt;',html)
    def test_unknown_top(self):
        d=self.spec();d['rawHtml']='<script>';self.invalid(d)
    def test_unknown_component(self):
        d=self.spec();d['sections'][0]['type']='raw';self.invalid(d)
    def test_unknown_field(self):
        d=self.spec();d['sections'][0]['script']='alert(1)';self.invalid(d)
    def test_chart_length(self):
        d=self.spec();d['sections'][2]['series'][0]['values'].pop();self.invalid(d)
    def test_chart_duplicate(self):
        d=self.spec();d['sections'][2]['labels'][1]=d['sections'][2]['labels'][0];self.invalid(d)
    def test_chart_negative_constant_and_zero(self):
        for vals in ([-8,-8,-8],[0,0,0],[-8,0,8]):
            d=self.spec();d['sections'][2]['series'][0]['values']=vals;self.assertIn('<svg',render(d))
    def test_table_width(self):
        d=self.spec('interactive-math');d['sections'][1]['rows'][0].pop();self.invalid(d)
    def test_unknown_node(self):
        d=self.spec('neural-network');d['sections'][0]['edges'][0]['to']='bad';self.invalid(d)
    def test_duplicate_node(self):
        d=self.spec('neural-network');d['sections'][0]['layers'][1][1]['id']='h1';self.invalid(d)
    def test_feedback_direction(self):
        d=self.spec('neural-network');d['sections'][0]['edges'][0]['feedback']=True;self.invalid(d)
    def test_quadratic_zero_a(self):
        d=self.spec('interactive-math');d['sections'][0]['a']=0;self.invalid(d)
    def test_nonfinite(self):
        d=self.spec();d['sections'][2]['series'][0]['values'][0]=float('nan');self.invalid(d)
    def test_duplicate_keys(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'x.json';p.write_text('{"version":1,"version":2}');self.assertRaises(ValueError,load,p)
    def test_multi_widgets(self):
        d=self.spec('interactive-math');d['sections'].append(copy.deepcopy(d['sections'][0]));html=render(d);self.assertIn('id="q0-a"',html);self.assertIn('id="q3-a"',html)
    def test_csp(self):
        html=render(self.spec());self.assertIn("connect-src 'none'",html);self.assertNotIn('<script src=',html)
if __name__=='__main__':unittest.main()
