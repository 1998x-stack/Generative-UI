#!/usr/bin/env python3
"""Export a static chart/diagram section to standalone SVG, no network."""
import argparse,re,sys
from pathlib import Path
from validate import ROOT,load,validate
sys.path.insert(0,str(ROOT))
from components.charts.render import render as chart
from components.diagrams.render import render as diagram

def export(doc,index,theme):
    validate(doc);s=doc['sections'][index];fn={'chart':chart,'diagram':diagram}.get(s['type'])
    if fn is None:raise ValueError('Only static chart and diagram sections support SVG export')
    html=fn(s,index,doc['lang']);svg=re.search(r'<svg\b.*?</svg>',html,re.S).group();css=(ROOT/'tokens/light.css').read_text()+(ROOT/'tokens/base.css').read_text()+(ROOT/'tokens/art-direction.css').read_text()
    if theme=='dark':css+=':root{--quiet-fill:#a0b8af}'+re.search(r':root\{[^}]+\}',(ROOT/'tokens/dark.css').read_text()).group()
    svg=svg.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ',1);idx=svg.index('>')+1
    # Native SVG standalone background + styles; add series key as SVG text for charts.
    style='<style><![CDATA['+css+']]></style>';bg='<rect width="100%" height="100%" fill="var(--surface)"/>'
    if s['type']=='chart':
        from components.common import e
        colors=['var(--accent)','var(--blue)','var(--orange)']; labels=''.join(f'<text x="{65+190*k}" y="286" style="fill:{colors[k]};font-size:12px">{e(z["name"][:22])}</text>' for k,z in enumerate(s['series']))
        labels+=f'<text x="65" y="306" style="font-size:12px">{e(s["unit"])}</text>';svg=svg.replace('viewBox="0 0 650 260"','viewBox="0 0 650 320"',1);svg=svg.replace('</svg>',labels+'</svg>')
    return svg[:idx]+style+bg+svg[idx:]
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('spec');p.add_argument('--section',type=int,required=True);p.add_argument('--theme',choices=['light','dark'],default='light');p.add_argument('-o','--output',required=True);a=p.parse_args()
    try:
        if a.section<0:raise ValueError('Section index must be non-negative')
        out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(export(load(a.spec),a.section,a.theme),encoding='utf8');print('EXPORTED:',out)
    except Exception as x:print('ERROR:',x,file=sys.stderr);sys.exit(1)
