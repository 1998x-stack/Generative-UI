#!/usr/bin/env python3
import argparse, sys
from pathlib import Path
from validate import load,validate,ROOT
sys.path.insert(0,str(ROOT))
from components.common import e
from components.layout.render import render as layout
from components.charts.render import render as chart
from components.diagrams.render import render as diagram
from components.mathematics.render import render as math_render

def render(doc):
    validate(doc); lang=doc['lang']; mode=doc['mode'];css='\n'.join((ROOT/'tokens'/x).read_text() for x in ['light.css','dark.css','base.css','art-direction.css']); js=(ROOT/'assets/runtime.js').read_text(); mapping={'chart':chart,'diagram':diagram,'quadratic':math_render}; sections='\n'.join(mapping.get(s['type'],layout)(s,i,lang) for i,s in enumerate(doc['sections']));sub=f'<p>{e(doc["subtitle"])}</p>' if doc.get('subtitle') else ''
    profile=doc.get('profile','editorial' if mode=='page' else 'technical')
    kicker=f'<p class="kicker">{e(doc["kicker"])}</p>' if doc.get('kicker') else ''
    takeaway=f'<p class="takeaway">{e(doc["takeaway"])}</p>' if doc.get('takeaway') else ''
    return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; connect-src 'none'; base-uri 'none'; form-action 'none'; object-src 'none'"><title>{e(doc['title'])}</title><style>{css}</style></head><body class="{mode} profile-{profile}"><main><header>{kicker}<h1>{e(doc['title'])}</h1>{sub}{takeaway}</header><div class="stack">{sections}</div></main><script>{js}</script></body></html>'''
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('spec');p.add_argument('-o','--output',required=True);a=p.parse_args()
    try:
        text=render(load(a.spec));out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(text,encoding='utf-8');print('RENDERED:',out)
    except Exception as x:print('ERROR:',x,file=sys.stderr);sys.exit(1)
