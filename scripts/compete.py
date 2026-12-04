#!/usr/bin/env python3
"""Deterministic design search; no external model calls or invented aesthetic scores."""
import argparse, hashlib, importlib.util, json, re, shutil, sys
from pathlib import Path
from html import escape
from validate import load,validate,ROOT
from render import render,available_variants,eligible_pairs

GOALS=('narrative','compare','explore','reference','overview')
VIEWPORTS=(360,768,1280)
THEMES=('light','dark')
POLICIES={
 'narrative': ['flow','focus','rail','spread','studio'],
 'compare': ['spread','flow','focus','rail','studio'],
 'explore': ['studio','flow','focus','rail','spread'],
 'reference': ['rail','focus','flow','spread','studio'],
 'overview': ['focus','flow','rail','spread','studio'],
}
LABELS={
 'flow': ('线性叙事 / Flow','保持逐段阅读与原始节奏。'),
 'focus': ('视觉焦点 / Focus','突出主图与阅读节奏，减少容器装饰。'),
 'rail': ('编辑侧栏 / Rail','宽屏将导语与主体并置；窄屏恢复顺序。'),
 'spread': ('证据并列 / Spread','宽屏并列相邻图表，适合对照观察。'),
 'studio': ('交互工作台 / Studio','宽屏图形和参数同屏；窄屏顺序展开。'),
}
def infer_goal(d):
    if any(s['type']=='quadratic' for s in d['sections']):return 'explore'
    if eligible_pairs(d):return 'compare'
    if d.get('profile')=='technical':return 'reference'
    return 'narrative'

def canonical_hash(doc):
    return hashlib.sha256(json.dumps(doc,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def fingerprint(html):
    # All sections and the complete header must remain byte-equivalent; layout may wrap, but not edit or reorder them.
    return (re.findall(r'<header>.*?</header>',html,re.S),re.findall(r'<section\b.*?</section>',html,re.S))

def rank_candidates(candidates,goal,mobile_first=False):
    order=POLICIES[goal].copy()
    if mobile_first: order=[v for v in order if v in ('flow','focus')]+[v for v in order if v not in ('flow','focus')]
    passed=[c for c in candidates if c['content_gate'] and c['browser_gate']=='passed']
    rank=sorted(passed,key=lambda c:order.index(c['variant']))
    return [c['variant'] for c in rank]

def browser_status(rows):
    expected={(w,t) for w in VIEWPORTS for t in THEMES}
    actual={(r['width'],r['theme']) for r in rows}
    return 'passed' if len(rows)==len(expected) and actual==expected and all(r['passed'] for r in rows) else 'failed'

def gallery(report,out):
    e=lambda s:escape(str(s),quote=True)
    cards=[]
    for c in report['candidates']:
        v=c['variant'];label,desc=LABELS[v]; shot=out/'screenshots'/f'{v}-1280-light.png'
        preview=(f'<a href="screenshots/{v}-1280-light.png"><img src="screenshots/{v}-1280-light.png" alt="{e(label)} 桌面截图"></a>' if shot.exists() else '<p>未运行浏览器截图。</p>')
        status='浏览器通过' if c['browser_gate']=='passed' else '浏览器未验证' if c['browser_gate']=='not_run' else '浏览器失败'
        cards.append(f'<article><small>{e(status)} · {"内容一致" if c["content_gate"] else "内容不一致"}</small><h2>{e(label)}</h2><p>{e(desc)}</p><a href="{v}.html">打开交互页面</a>{preview}</article>')
    pick=report['policy_preference'] or '无（未通过或未验证）';title=e(report['title'])
    (out/'index.html').write_text(f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>设计竞优 · {title}</title><style>*{{box-sizing:border-box}}body{{margin:0;background:#fafaf8;color:#202725;font:15px/1.6 system-ui,sans-serif}}main{{max-width:1250px;margin:auto;padding:clamp(16px,4vw,48px)}}header{{max-width:780px;margin-bottom:30px}}h1{{font-size:clamp(24px,3.6vw,38px);line-height:1.2;letter-spacing:-.03em}}h2{{font-size:19px;margin:8px 0}}p,small{{color:#525e59}}a{{color:#146b5c;font-weight:600}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,285px),1fr));gap:24px}}article{{border-top:2px solid #d4dcd6;padding-top:16px;min-width:0}}img{{width:100%;max-height:490px;object-fit:contain;object-position:top;border:1px solid #d4dcd6;display:block;margin-top:12px;background:white}}@media(prefers-color-scheme:dark){{body{{background:#161b19;color:#e9efeb}}p,small{{color:#b0bdb4}}a{{color:#83d6c0}}article,img{{border-color:#43524a}}}}</style></head><body><main><header><small>DESIGN EXPLORATION / 03</small><h1>{title}</h1><p>目标：{e(report['goal'])} · 规则首选：{e(pick)}。该选择仅代表场景适配规则，不是审美或传播效果的实测结论。请比较截图并打开原页面验证阅读体验。</p><a href="report.json">审计报告 JSON</a> · <a href="source.json">共同内容源</a></header><div class="grid">{''.join(cards)}</div></main></body></html>''',encoding='utf-8')

def compete(doc,out,goal=None,browser=False,mobile_first=False):
    validate(doc);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    goal_source='explicit' if goal else 'inferred';goal=goal or infer_goal(doc)
    if goal not in GOALS:raise ValueError('unknown goal')
    baseline=fingerprint(render(doc));source_hash=canonical_hash(doc);candidates=[]
    (out/'source.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2),encoding='utf-8')
    for v in available_variants(doc):
        html=render(doc,v);file=out/f'{v}.html';file.write_text(html,encoding='utf-8')
        candidates.append(dict(variant=v,content_gate=fingerprint(html)==baseline,source_sha256=source_hash,browser_gate='not_run',html=file.name,html_sha256=hashlib.sha256(html.encode()).hexdigest(),strategy=LABELS[v][1]))
    browser_error=None
    # Old screenshots must never be presented as evidence for a new run.
    for v in LABELS:
        for w in VIEWPORTS:
            for t in THEMES:
                (out/'screenshots'/f'{v}-{w}-{t}.png').unlink(missing_ok=True)
    (out/'screenshots'/'browser-report.json').unlink(missing_ok=True)
    if browser:
        try:
            spec=importlib.util.spec_from_file_location('visual_review',ROOT/'scripts/visual-review.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
            rows=mod.review([out/c['html'] for c in candidates if c['content_gate']],out/'screenshots')
            for c in candidates:
                rr=[r for r in rows if r['file']==c['html']];c['browser_gate']=browser_status(rr);c['browser_cases']=len(rr);c['browser_passed_cases']=sum(r['passed'] for r in rr);c['issues']=[dict(width=r['width'],theme=r['theme'],issues=r['issues']) for r in rr if not r['passed']];c['geometry']=[dict(width=r['width'],theme=r['theme'],**r['checks'].get('geometry',{})) for r in rr]
        except Exception as exc:
            browser_error=f'{type(exc).__name__}: {exc}'
            for c in candidates:c['browser_gate']='error'
    ranking=rank_candidates(candidates,goal,mobile_first)
    report=dict(version='3.0.0',title=doc['title'],source_sha256=source_hash,goal=goal,goal_source=goal_source,mobile_first=mobile_first,candidates=candidates,eligible_ranking=ranking,policy_preference=ranking[0] if ranking else None,selection_status='policy_preference_pending_visual_review' if ranking else 'no_verified_preference',browser_error=browser_error,visual_score=None,communication_effect=None,manual_review_required=True)
    (out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');gallery(report,out)
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('spec');p.add_argument('--out',required=True);p.add_argument('--goal',choices=GOALS);p.add_argument('--browser',action='store_true');p.add_argument('--mobile-first',action='store_true');a=p.parse_args()
    try:
        report=compete(load(a.spec),a.out,a.goal,a.browser,a.mobile_first)
        print(json.dumps({k:report[k] for k in ('goal','goal_source','policy_preference','selection_status','browser_error')},ensure_ascii=False,indent=2))
        sys.exit(1 if a.browser and (not report['policy_preference'] or any(c['browser_gate']!='passed' or not c['content_gate'] for c in report['candidates'])) else 0)
    except Exception as exc:print(f'ERROR: {exc}',file=sys.stderr);sys.exit(1)
