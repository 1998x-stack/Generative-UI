#!/usr/bin/env python3
"""Aggregate explicit visual reviews; never synthesize subjective scores."""
import argparse,hashlib,json,sys
from pathlib import Path
from validate import load

WEIGHTS={'hierarchy':25,'composition':20,'legibility':20,'communication':20,'task_fit':15}

def select(report,review,root):
    root=Path(root); eligible={c['variant']:c for c in report['candidates'] if c['content_gate'] and c['browser_gate']=='passed'}
    if not eligible:raise ValueError('no hard-gate eligible candidates')
    if not isinstance(review.get('reviewer'),str) or not review['reviewer'].strip():raise ValueError('explicit reviewer required')
    if review.get('source_sha256')!=report['source_sha256']:raise ValueError('source digest mismatch')
    if review.get('kind') not in ('human','agent_visual_review'):raise ValueError('review kind must be human or agent_visual_review')
    rows=review.get('reviews',[])
    if not isinstance(rows,list) or len(rows)!=len(eligible) or {r['variant'] for r in rows}!=set(eligible):raise ValueError('review every eligible candidate exactly once')
    result=[]
    for row in rows:
        v=row['variant'];c=eligible[v];html=root/c['html']
        if row.get('html_sha256')!=c['html_sha256'] or hashlib.sha256(html.read_bytes()).hexdigest()!=c['html_sha256']:raise ValueError('candidate digest mismatch: '+v)
        shots=row.get('screenshots',[])
        # Require evidence at both extremes, light and dark; screenshot files must be present.
        expected={f'screenshots/{v}-{w}-{t}.png' for w in (360,1280) for t in ('light','dark')}
        allowed={f'screenshots/{v}-{w}-{t}.png' for w in (360,768,1280) for t in ('light','dark')}
        if not expected.issubset(shots) or not set(shots).issubset(allowed) or not all((root/x).is_file() for x in shots):raise ValueError('missing or invalid screenshot evidence: '+v)
        ratings=row.get('ratings',{})
        if set(ratings)!=set(WEIGHTS):raise ValueError('incomplete criteria: '+v)
        for k,r in ratings.items():
            if type(r.get('score')) is not int or not 1<=r['score']<=5 or not isinstance(r.get('evidence'),str) or not r['evidence'].strip():raise ValueError('score 1–5 and observation required: '+v+'/'+k)
        veto=row.get('veto',[])
        if not isinstance(veto,list) or any(not isinstance(x,str) or not x.strip() for x in veto):raise ValueError('invalid veto')
        result.append({'variant':v,'score':sum(WEIGHTS[k]*ratings[k]['score'] for k in WEIGHTS)/5,'veto':veto})
    valid=sorted((x for x in result if not x['veto']),key=lambda x:-x['score']);top=[x['variant'] for x in valid if valid and x['score']==valid[0]['score']]
    return {'kind':'explicit_subjective_review','reviewer':review['reviewer'],'review_kind':review['kind'],'source_sha256':report['source_sha256'],'weights':WEIGHTS,'results':result,'selection':top[0] if len(top)==1 else None,'tied':top if len(top)>1 else [],'status':'selected' if len(top)==1 else 'tie_needs_review' if top else 'all_vetoed','communication_effect':None,'note':'Ratings are subjective judgments, not measured reading or learning outcomes.'}

def template(report):
    return {'kind':'agent_visual_review','reviewer':'','source_sha256':report['source_sha256'],'reviews':[{'variant':c['variant'],'html_sha256':c['html_sha256'],'screenshots':[f'screenshots/{c["variant"]}-{w}-{t}.png' for w in (360,1280) for t in ('light','dark')],'ratings':{k:{'score':None,'evidence':''} for k in WEIGHTS},'veto':[]} for c in report['candidates'] if c['content_gate'] and c['browser_gate']=='passed']}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('report');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--template',action='store_true');g.add_argument('--review');p.add_argument('--out',required=True);a=p.parse_args()
    try:
        report=load(a.report);res=template(report) if a.template else select(report,load(a.review),Path(a.report).parent);Path(a.out).write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(res,ensure_ascii=False,indent=2))
    except Exception as exc:print('ERROR:',exc,file=sys.stderr);sys.exit(1)
