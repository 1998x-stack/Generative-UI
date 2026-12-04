#!/usr/bin/env python3
"""Explainable communication preflight; warnings are not subjective scores."""
import argparse,json,sys
from pathlib import Path
from validate import load,validate

def review(d):
    validate(d); issues=[]
    def warn(code,path,reason,action):issues.append(dict(code=code,path=path,reason=reason,action=action))
    if not d.get('takeaway'):warn('C01','/takeaway','No explicit central takeaway.','Add one if the genre permits; use a real question for discovery tasks.')
    if len(d['title'])>64:warn('A01','/title','Long headline may wrap poorly.','Inspect at 360 px; shorten without dropping necessary context.')
    for i,s in enumerate(d['sections']):
        path=f'/sections/{i}';t=s['type']
        if t in ('chart','diagram','quadratic') and not s.get('insight'):warn('C02',path,'No local reading cue.','Consider a concise, evidence-backed interpretation or task instruction.')
        if t=='chart' and s['kind']=='line' and s.get('xScale','category')=='category':
            try: xs=[float(x) for x in s['labels']]; diffs=[b-a for a,b in zip(xs,xs[1:])]
            except ValueError: diffs=[]
            if diffs and max(diffs)-min(diffs)>1e-9:warn('D01',path,'Numeric labels have uneven increments but are equally spaced.','Use xScale: linear when labels are quantities; otherwise explicitly label as categories.')
        if t=='chart' and len(s['labels'])>8:warn('A02',path,'Many tick labels on a narrow viewport.','Check label collisions; split the chart or provide a table.')
        if t in ('text','note') and len(s['body'])>900:warn('C03',path,'Long uninterrupted prose block.','Break by meaning; preserve evidence and context.')
    if d.get('profile')=='lesson' and not any(s['type']=='checkpoint' for s in d['sections']):warn('C04','/sections','No transfer or self-check question.','Consider a checkpoint if useful.')
    return {'kind':'heuristic_preflight','warnings':issues,'manual_review_required':True,'measured_communication_effect':None}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('spec');p.add_argument('--out');a=p.parse_args()
    try:
        result=json.dumps(review(load(a.spec)),ensure_ascii=False,indent=2)
        if a.out:Path(a.out).write_text(result,encoding='utf-8')
        print(result)
    except Exception as exc:print(f'ERROR: {exc}',file=sys.stderr);sys.exit(1)
