"""V4 deterministic diagnostics, never an aesthetic score."""
import hashlib, importlib.util, json
from pathlib import Path
from compete import canonical_hash, fingerprint, browser_status, rank_candidates, GOALS
from render import render, available_variants
from validate import validate
ROOT=Path(__file__).resolve().parents[1]
RECIPES={
 'chart-compact': {'css':'@container (max-width:620px){.chart-wide{display:none}.chart-mobile{display:block}}','type':'chart'},
 'chart-label-plus': {'css':'.chart-viewport .figure text{font-size:15px!important}.chart-viewport .figure .bar-label{font-size:14px!important}','type':'chart'},
 'math-label-plus': {'css':'[data-quadratic] .figure [data-grid] text{font-size:14px}','type':'quadratic'},
}
CODES=('SVG_OVERLAP','SVG_OUTSIDE','SVG_SMALL','HTML_SMALL')
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def dump(path,value):Path(path).write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
def read(path):return json.loads(Path(path).read_text(encoding='utf-8'))
def loadmod(name,file):
    spec=importlib.util.spec_from_file_location(name,ROOT/'scripts'/file);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

def patch(html,recipe):
    if recipe not in RECIPES:raise ValueError('unknown recipe')
    if html.count('</style>')!=1:raise ValueError('unexpected structured HTML')
    return html.replace('</style>','\n/* V4 '+recipe+' */\n'+RECIPES[recipe]['css']+'\n</style>',1)

def summarize(rows):
    counts={k:0 for k in CODES};by_case={};observations=[]
    for r in rows:
        fs=r['checks']['critic']['findings'];case=f"{r['width']}-{r['theme']}";by_case[case]={k:0 for k in CODES}
        for f in fs:
            code=f['code'];n=f['detail'].get('count',1);counts[code]+=n;by_case[case][code]+=n;observations.append({'case':case,**f})
    return {'counts':counts,'by_case':by_case,'observations':observations,'penalty':[counts[k] for k in CODES]}

def check_rows(rows,html,shots):
    if len(rows)!=6 or {(r['width'],r['theme']) for r in rows}!={(w,t) for w in (360,768,1280) for t in ('light','dark')}:raise ValueError('incomplete browser matrix')
    for r in rows:
        expected=f"{html.stem}-{r['width']}-{r['theme']}.png"
        if r['file']!=html.name or r['html_sha256']!=sha(html) or r['screenshot']!=expected or r['screenshot_sha256']!=sha(shots/expected):raise ValueError('stale evidence')
    return browser_status(rows)

def improvement(before,after):
    return set(before['by_case'])==set(after['by_case']) and all(after['by_case'][c][k]<=before['by_case'][c][k] for c in before['by_case'] for k in CODES) and any(after['counts'][k]<before['counts'][k] for k in CODES)

def choose(candidates,goal,mobile_first=False):
    eligible=[c for c in candidates if c['content_gate'] and c['browser_gate']=='passed' and c.get('diagnostics') is not None]
    order=rank_candidates(eligible,goal,mobile_first)
    if not order:return None
    return min(eligible,key=lambda c:(tuple(c['diagnostics']['penalty']),order.index(c['variant'])))['variant']

def context(doc,variant,goal):return {'profile':doc.get('profile','editorial' if doc['mode']=='page' else 'technical'),'mode':doc['mode'],'variant':variant,'goal':goal,'types':sorted({s['type'] for s in doc['sections']})}
def memory_match(entries,ctx):
    return [e for e in entries if e.get('status')=='approved' and e.get('context')==ctx and e.get('recipe') in RECIPES]

def run(doc,out,goal=None,browser=True,mobile_first=False,rounds=1,memory=None):
    validate(doc);out=Path(out);out.mkdir(parents=True,exist_ok=False)
    if not 0<=rounds<=2:raise ValueError('rounds must be 0–2')
    comp=loadmod('competition_v4','compete.py');goal_source='explicit' if goal else 'inferred';goal=goal or comp.infer_goal(doc)
    if goal not in GOALS:raise ValueError('unknown goal')
    dump(out/'source.json',doc);source_hash=canonical_hash(doc);baseline=render(doc);pre=loadmod('preflight_v4','design-review.py').review(doc);dump(out/'preflight.json',pre)
    entries=read(memory)['entries'] if memory else [];vr=None;error=None
    if browser:
        try:vr=loadmod('browser_v4','visual-review.py')
        except Exception as exc:error=type(exc).__name__+': '+str(exc)
    candidates=[];attempts=[]
    for variant in available_variants(doc):
        folder=out/variant;folder.mkdir();html=folder/'baseline.html';original=render(doc,variant);html.write_text(original,encoding='utf-8');ctx=context(doc,variant,goal)
        c={'variant':variant,'context':ctx,'content_gate':fingerprint(original)==fingerprint(baseline),'browser_gate':'not_run','diagnostics':None,'html':str(html.relative_to(out)),'html_sha256':sha(html),'memory_matches':[e['id'] for e in memory_match(entries,ctx)],'accepted_recipes':[]}
        def measure(path):
            shots=path.parent/(path.stem+'-evidence');rows=vr.review([path],shots);gate=check_rows(rows,path,shots);return gate,summarize(rows),str((shots/'browser-report.json').relative_to(out))
        if vr and c['content_gate']:
            try:
                gate,diag,ev=measure(html);c.update(browser_gate=gate,diagnostics=diag,evidence=ev);current=original
                for rnd in range(rounds):
                    if c['browser_gate']!='passed' or not c['diagnostics']['counts']['SVG_SMALL']:break
                    recipes=[e['recipe'] for e in memory_match(entries,ctx)]+list(RECIPES)
                    recipes=list(dict.fromkeys(r for r in recipes if r not in c['accepted_recipes'] and RECIPES[r]['type'] in ctx['types']))
                    accepted=False
                    for recipe in recipes:
                        trial=folder/f'round-{rnd+1}-{recipe}.html';text=patch(current,recipe);trial.write_text(text,encoding='utf-8')
                        gate2,diag2,ev2=measure(trial);keep=gate2=='passed' and fingerprint(text)==fingerprint(baseline) and improvement(c['diagnostics'],diag2)
                        a={'variant':variant,'context':ctx,'recipe':recipe,'before_html':c['html'],'before_sha256':c['html_sha256'],'before_evidence':c['evidence'],'before':c['diagnostics'],'after_html':str(trial.relative_to(out)),'after_sha256':sha(trial),'after_evidence':ev2,'after':diag2,'after_gate':gate2,'accepted':keep};attempts.append(a)
                        if keep:
                            c.update(html=a['after_html'],html_sha256=a['after_sha256'],diagnostics=diag2,evidence=ev2);c['accepted_recipes'].append(recipe);current=text;accepted=True;break
                    if not accepted:break
            except Exception as exc:c.update(browser_gate='error',error=type(exc).__name__+': '+str(exc))
        elif browser:c['browser_gate']='error' if error else 'failed'
        candidates.append(c)
    choice=choose(candidates,goal,mobile_first);status='verified_rule_preference' if choice else 'unverified_no_selection';report={'version':'4.0.0','source_sha256':source_hash,'goal':goal,'goal_source':goal_source,'mobile_first':mobile_first,'mode':'browser_geometry' if vr else 'static_only','browser_error':error,'candidates':candidates,'attempts':attempts,'selection':choice,'status':status,'aesthetic_score':None,'communication_effect':None,'visual_review':'not_performed','thresholds':{'svg_font_css_px':11,'html_font_css_px':12},'note':'Measured geometry + explicit goal policy, not aesthetic ranking; warnings are diagnostic proxies.'};dump(out/'report.json',report);return report
