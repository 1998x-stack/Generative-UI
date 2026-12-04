#!/usr/bin/env python3
import argparse, json, subprocess, sys, importlib.util, datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--browser',action='store_true');p.add_argument('--out',default=str(ROOT/'evals/results'));a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
proc=subprocess.run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-v'],capture_output=True,text=True,cwd=ROOT);log=proc.stdout+proc.stderr;print(log);(out/'unit-test.log').write_text(log)
summary={'unit_passed':proc.returncode==0,'browser_requested':a.browser,'browser_passed':None,'browser_cases':0,'manual_visual_score':None}
if a.browser:
    spec=importlib.util.spec_from_file_location('visual_review',ROOT/'scripts/visual-review.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    results=module.review([x for x in sorted((ROOT/'examples').glob('*.html')) if x.stem!='index'],out/'screenshots');summary.update(browser_passed=all(r['passed'] for r in results),browser_cases=len(results),browser_pass_count=sum(r['passed'] for r in results))
(out/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2));sys.exit(0 if summary['unit_passed'] and summary['browser_passed'] is not False else 1)
