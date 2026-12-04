"""Optional human/vision reviewer handoff. No API key or model necessary; no network calls."""
import argparse,json,sys
from pathlib import Path
from critic_core import read,dump,sha,check_rows,summarize
from design_memory import inside
WEIGHTS={'hierarchy':25,'composition':20,'legibility':20,'communication':20,'task_fit':15}
def manifest(report_path):
 root=Path(report_path).resolve().parent;r=read(report_path);rows=[]
 for c in r['candidates']:
    if not c['content_gate'] or c['browser_gate']!='passed':continue
    html=inside(root,c['html']);ev=inside(root,c['evidence']);data=read(ev)
    if sha(html)!=c['html_sha256'] or check_rows(data,html,ev.parent)!='passed' or summarize(data)!=c['diagnostics']:raise ValueError('stale or invalid candidate')
    rows.append({'variant':c['variant'],'html_sha256':sha(html),'evidence_sha256':sha(ev),'screenshots':[{'path':str((ev.parent/x['screenshot']).relative_to(root)),'sha256':x['screenshot_sha256']} for x in data],'ratings':{k:{'score':None,'observation':''} for k in WEIGHTS},'veto':[]})
 return {'report_sha256':sha(report_path),'kind':'','reviewer':'','reviews':rows}
def select(report_path,review):
 expected=manifest(report_path)
 if not expected['reviews']:raise ValueError('no verified candidates')
 if review.get('report_sha256')!=expected['report_sha256'] or review.get('kind') not in ('human','agent_visual_review') or not isinstance(review.get('reviewer'),str) or not review['reviewer'].strip():raise ValueError('review provenance missing')
 rows=review['reviews'];ref={x['variant']:x for x in expected['reviews']}
 if len(rows)!=len(ref) or {x['variant'] for x in rows}!=set(ref):raise ValueError('review all eligible candidates exactly once')
 result=[]
 for x in rows:
    e=ref[x['variant']]
    if any(x[k]!=e[k] for k in ('html_sha256','evidence_sha256','screenshots')):raise ValueError('evidence manifest mismatch')
    if set(x['ratings'])!=set(WEIGHTS):raise ValueError('ratings missing')
    for v in x['ratings'].values():
        if type(v.get('score')) is not int or not 1<=v['score']<=5 or not isinstance(v.get('observation'),str) or not v['observation'].strip():raise ValueError('explicit observation required')
    if not isinstance(x['veto'],list) or any(not isinstance(v,str) or not v.strip() for v in x['veto']):raise ValueError('invalid veto')
    result.append({'variant':x['variant'],'score':sum(WEIGHTS[k]*x['ratings'][k]['score'] for k in WEIGHTS)/5,'veto':x['veto']})
 valid=sorted((x for x in result if not x['veto']),key=lambda x:-x['score']);top=[x['variant'] for x in valid if x['score']==valid[0]['score']]
 return {'kind':'external_subjective_review','reviewer':review['reviewer'],'review_kind':review['kind'],'report_sha256':expected['report_sha256'],'results':result,'selection':top[0] if len(top)==1 else None,'status':'selected' if len(top)==1 else 'tie' if top else 'all_vetoed','communication_effect':None,'note':'Externally supplied judgments; no proof the reviewer actually inspected images.'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('report');p.add_argument('--out',required=True);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--template',action='store_true');g.add_argument('--review');a=p.parse_args()
 try:dump(a.out,manifest(a.report) if a.template else select(a.report,read(a.review)))
 except Exception as exc:print('ERROR:',exc,file=sys.stderr);sys.exit(1)
