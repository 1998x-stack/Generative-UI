#!/usr/bin/env python3
"""Offline browser checks + screenshots. Not a substitute for visual inspection."""
import argparse, json, os, shutil, sys, hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright

def review(files,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True); results=[]
    executable=os.getenv('CHROMIUM_PATH') or shutil.which('chromium') or shutil.which('chromium-browser')
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True,**({'executable_path':executable} if executable else {}))
        for file in files:
            file=Path(file).resolve()
            for width in (360,768,1280):
                for theme in ('light','dark'):
                    ctx=browser.new_context(viewport={'width':width,'height':900},color_scheme=theme, reduced_motion='reduce',device_scale_factor=1,offline=True)
                    page=ctx.new_page(); errors=[];network=[]
                    page.on('pageerror',lambda err: errors.append(str(err)))
                    page.on('request',lambda req:network.append(req.url) if req.url.startswith(('http:','https:')) else None)
                    page.set_content(file.read_text(encoding='utf-8'),wait_until='load');page.evaluate('document.fonts.ready');
                    checks=page.evaluate('''() => {
                      const root=document.documentElement, ids=[...document.querySelectorAll('[id]')].map(x=>x.id);
                      const rgb=v=>v.trim().match(/^#([0-9a-f]{6})$/i)?.[1]?.match(/../g).map(x=>parseInt(x,16)/255);
                      const lum=v=>v.map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4).reduce((s,x,i)=>s+x*[.2126,.7152,.0722][i],0);
                      const st=getComputedStyle(root), ratio=(a,b)=>{let x=lum(rgb(st.getPropertyValue(a))),y=lum(rgb(st.getPropertyValue(b)));return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
                      let contrast={};if(rgb(st.getPropertyValue('--bg')))for(const bg of ['--bg','--surface'])for(const fg of ['--ink','--muted','--accent'])contrast[fg+'/'+bg]=Math.round(ratio(fg,bg)*100)/100;
                      const visible=e=>!!(e.offsetWidth||e.offsetHeight||e.getClientRects().length);
                      const bounds=e=>Math.round(e.getBoundingClientRect().width);
                      const figures=[...document.querySelectorAll('.chart-viewport, [data-quadratic]>.figure')].filter(visible);
                      const geometry={documentHeight:root.scrollHeight,mainWidth:bounds(document.querySelector('main')),minVisualWidth:figures.length?Math.min(...figures.map(bounds)):null,pairColumns:[...document.querySelectorAll('.pair')].map(e=>getComputedStyle(e).gridTemplateColumns),studioColumns:[...document.querySelectorAll('[data-quadratic]')].map(e=>getComputedStyle(e).gridTemplateColumns)};
                      return {geometry,overflow:root.scrollWidth>innerWidth+1,duplicateIds:ids.length-new Set(ids).size,unlabeledInputs:[...document.querySelectorAll('input')].filter(x=>!x.labels?.length&&!x.getAttribute('aria-label')).length,unnamedSvg:[...document.querySelectorAll('svg[role=img]')].filter(x=>!x.getAttribute('aria-label')&&!x.getAttribute('aria-labelledby')).length,headingCount:document.querySelectorAll('h1').length,contrast,brokenLabels:[...document.querySelectorAll('[aria-labelledby]')].filter(x=>x.getAttribute('aria-labelledby').split(/\\s+/).some(id=>!document.getElementById(id))).length};
                    }''')
                    issues=[]
                    if checks['overflow']:issues.append('horizontal document overflow')
                    for k in ['duplicateIds','unlabeledInputs','unnamedSvg','brokenLabels']:
                        if checks[k]:issues.append(f'{k}: {checks[k]}')
                    if checks['headingCount']!=1:issues.append('expected exactly one h1')
                    if any(v<4.5 for v in checks['contrast'].values()):issues.append('token contrast below 4.5')
                    checks['critic']=page.evaluate((Path(__file__).resolve().parents[1]/'assets/critic.js').read_text(encoding='utf-8'))
                    shot=out/f'{file.stem}-{width}-{theme}.png';page.screenshot(path=str(shot),full_page=True,animations='disabled')
                    interaction=[]
                    for w in page.locator('[data-quadratic]').all():
                        a=w.locator('[data-coeff=a]');b=w.locator('[data-coeff=b]');c=w.locator('[data-coeff=c]');
                        orig=[x.input_value() for x in (a,b,c)]; orig_eq=w.locator('[data-equation]').inner_text();
                        a.focus();a.press('End');a.press('ArrowLeft');
                        av=float(a.input_value());bv=float(b.input_value());cv=float(c.input_value());expected=bv*bv-4*av*cv
                        observed=float(w.locator('[data-discriminant]').inner_text());
                        if abs(expected-observed)>.011:issues.append('discriminant mismatch after keyboard update')
                        if w.locator('[data-equation]').inner_text()==orig_eq and orig[0]!=a.input_value():issues.append('equation did not update')
                        # exercise exact zero roots and extreme vertex
                        for el,val in [(a,'0.25'),(b,'4'),(c,'-4')]:el.evaluate('(el,v)=>{el.value=v;el.dispatchEvent(new Event("input",{bubbles:true}));}',val)
                        if w.locator('[data-vertex-text]').inner_text()!='(-8, -20)':issues.append('extreme vertex incorrect')
                        for el,val in [(a,'1'),(b,'0'),(c,'0')]:el.evaluate('(el,v)=>{el.value=v;el.dispatchEvent(new Event("input",{bubbles:true}));}',val)
                        if w.locator('[data-roots]').inner_text()!='1':issues.append('double root incorrect')
                        if w.locator('[data-root-markers] circle').count()!=1:issues.append('double root marker incorrect')
                        c.evaluate('(el)=>{el.value=2;el.dispatchEvent(new Event("input",{bubbles:true}));}')
                        if w.locator('[data-root-markers] circle').count()!=0:issues.append('nonreal root marker incorrect')
                        w.locator('[data-reset]').click()
                        if [x.input_value() for x in (a,b,c)]!=orig:issues.append('reset failed')
                        if w.locator('[data-equation]').inner_text()!=orig_eq:issues.append('reset readout failed')
                        interaction=['keyboard update','discriminant','extreme vertex','double root','reset']
                    for cp in page.locator('details.checkpoint').all():
                        summary=cp.locator('summary');answer=cp.locator('p');
                        if answer.is_visible():issues.append('answer initially visible')
                        summary.focus();summary.press('Enter')
                        if not answer.is_visible():issues.append('checkpoint did not reveal')
                        summary.press('Enter')
                        if answer.is_visible():issues.append('checkpoint did not close')
                        interaction.append('checkpoint keyboard reveal/close')
                    if errors:issues+=errors
                    if network:issues.append('external requests: '+str(network))
                    results.append(dict(file=file.name,width=width,theme=theme,checks=checks,interaction=interaction,issues=issues,screenshot=shot.name,screenshot_sha256=hashlib.sha256(shot.read_bytes()).hexdigest(),html_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),passed=not issues))
                    print(f'{file.name} {width} {theme}: {"PASS" if not issues else issues}',flush=True);ctx.close()
        browser.close()
    (out/'browser-report.json').write_text(json.dumps(results,indent=2),encoding='utf-8');return results
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('html',nargs='+');ap.add_argument('--out',default='review');a=ap.parse_args();rs=review(a.html,a.out);sys.exit(0 if all(r['passed'] for r in rs) else 1)
