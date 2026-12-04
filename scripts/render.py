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

VARIANTS = ('flow','rail','spread','focus','studio')
def eligible_pairs(doc):
    # Only adjacent independent chart panels; never move lessons, evidence, or checkpoints.
    if doc['mode'] != 'page' or doc.get('profile') == 'lesson': return []
    pairs=[];i=0;sections=doc['sections']
    while i+1<len(sections):
        a,b=sections[i:i+2]
        if a['type']==b['type']=='chart' and all(len(x['labels'])<=8 and len(x['series'])<=2 for x in (a,b)):
            pairs.append((i,i+1));i+=2
        else:i+=1
    return pairs

def available_variants(doc):
    v=['flow','focus']
    if doc['mode']=='page' and doc.get('profile')!='lesson': v.append('rail')
    if eligible_pairs(doc):v.append('spread')
    if any(s['type']=='quadratic' for s in doc['sections']):v.append('studio')
    return v

def render(doc, variant='flow'):
    validate(doc)
    if variant not in available_variants(doc): raise ValueError('Inapplicable or unknown composition: '+str(variant))
    lang=doc['lang']; mode=doc['mode'];css='\n'.join((ROOT/'tokens'/x).read_text() for x in ['light.css','dark.css','base.css','art-direction.css']); js=(ROOT/'assets/runtime.js').read_text(); mapping={'chart':chart,'diagram':diagram,'quadratic':math_render}; parts=[mapping.get(s['type'],layout)(s,i,lang) for i,s in enumerate(doc['sections'])]; sections='\n'.join(parts);sub=f'<p>{e(doc["subtitle"])}</p>' if doc.get('subtitle') else ''
    if variant != 'flow':
        css+='\n'+(ROOT/'tokens/competition.css').read_text()
        if variant=='spread':
            starts={a for a,b in eligible_pairs(doc)}; chunks=[];i=0
            while i<len(parts):
                if i in starts:chunks.append('<div class="pair">'+parts[i]+parts[i+1]+'</div>');i+=2
                else:chunks.append(parts[i]);i+=1
            sections='\n'.join(chunks)
    variant_class='' if variant=='flow' else ' variant-'+variant
    profile=doc.get('profile','editorial' if mode=='page' else 'technical')
    kicker=f'<p class="kicker">{e(doc["kicker"])}</p>' if doc.get('kicker') else ''
    takeaway=f'<p class="takeaway">{e(doc["takeaway"])}</p>' if doc.get('takeaway') else ''
    return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; connect-src 'none'; base-uri 'none'; form-action 'none'; object-src 'none'"><title>{e(doc['title'])}</title><style>{css}</style></head><body class="{mode} profile-{profile}{variant_class}"><main><header>{kicker}<h1>{e(doc['title'])}</h1>{sub}{takeaway}</header><div class="stack">{sections}</div></main><script>{js}</script></body></html>'''
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('spec');p.add_argument('-o','--output',required=True);p.add_argument('--variant',choices=VARIANTS,default='flow');a=p.parse_args()
    try:
        text=render(load(a.spec),a.variant);out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(text,encoding='utf-8');print('RENDERED:',out)
    except Exception as x:print('ERROR:',x,file=sys.stderr);sys.exit(1)
