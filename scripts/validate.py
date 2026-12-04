#!/usr/bin/env python3
import json, math, sys, argparse
from pathlib import Path
from jsonschema import Draft202012Validator
ROOT=Path(__file__).resolve().parents[1]
SCHEMA=json.loads((ROOT/'schemas/ui.schema.json').read_text())

def load(p):
    def unique(items):
        obj={}
        for k,v in items:
            if k in obj: raise ValueError('Duplicate JSON key: '+k)
            obj[k]=v
        return obj
    return json.loads(Path(p).read_text(encoding='utf-8'),object_pairs_hook=unique,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('Invalid numeric constant '+x)))

def validate(doc):
    errs=sorted(Draft202012Validator(SCHEMA).iter_errors(doc),key=lambda x:str(list(x.path)))
    if errs:raise ValueError('\n'.join(f'{list(x.path)}: {x.message}' for x in errs[:5]))
    for i,s in enumerate(doc['sections']):
        t=s['type']; fail=lambda m: (_ for _ in ()).throw(ValueError(f'sections[{i}]: {m}'))
        if t=='chart':
            if len(set(s['labels']))!=len(s['labels']):fail('duplicate chart labels')
            if len(set(x['name'] for x in s['series']))!=len(s['series']):fail('duplicate series names')
            for z in s['series']:
                if len(z['values'])!=len(s['labels']):fail('series/labels length mismatch')
                if any(not math.isfinite(v) for v in z['values']):fail('nonfinite number')
            if 'focus' in s and s['focus']>=len(s['labels']):fail('focus index outside labels')
            if s.get('xScale')=='linear':
                if s['kind']!='line':fail('linear x scale requires line chart')
                try: xx=[float(v) for v in s['labels']]
                except ValueError:fail('linear x labels must be numbers')
                if any(not math.isfinite(v) for v in xx) or any(b<=a for a,b in zip(xx,xx[1:])) or not math.isfinite(xx[-1]-xx[0]):fail('linear x labels must be finite and strictly increasing with finite span')
            vals=[v for z in s['series'] for v in z['values']]
            if 0 < (max(max(vals),0)-min(min(vals),0) if s['kind']=='bar' else max(vals)-min(vals)) < 1e-9:fail('numeric span too small; rescale data and unit')
        if t=='table' and any(len(r)!=len(s['columns']) for r in s['rows']):fail('row width mismatch')
        if t=='diagram':
            layers={}; count=0
            for j,layer in enumerate(s['layers']):
                for n in layer:
                    if n['id'] in layers:fail('duplicate node id')
                    layers[n['id']]=j
            seen=set()
            for z in s['edges']:
                a,b=z['from'],z['to']
                if a not in layers or b not in layers:fail('unknown endpoint')
                if (a,b) in seen:fail('duplicate edge')
                seen.add((a,b))
                if z.get('feedback'):
                    count+=1
                    if layers[a]<=layers[b]:fail('feedback must point backward')
                elif layers[b]!=layers[a]+1:fail('forward edge must connect adjacent layers')
            if count>1:fail('only one feedback edge supported')
    return doc
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('spec');a=p.parse_args()
    try:validate(load(a.spec));print('VALID:',a.spec)
    except Exception as x:print('INVALID:',x,file=sys.stderr);sys.exit(1)
