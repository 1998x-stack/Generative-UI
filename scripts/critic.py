#!/usr/bin/env python3
import argparse,sys,json
from validate import load
from critic_core import run,GOALS
p=argparse.ArgumentParser();p.add_argument('spec');p.add_argument('--out',required=True);p.add_argument('--goal',choices=GOALS);p.add_argument('--mobile-first',action='store_true');p.add_argument('--static-only',action='store_true');p.add_argument('--rounds',type=int,choices=(0,1,2),default=1);p.add_argument('--memory');a=p.parse_args()
try:
 r=run(load(a.spec),a.out,a.goal,not a.static_only,a.mobile_first,a.rounds,a.memory);print(json.dumps({k:r[k] for k in ('mode','status','selection','visual_review','browser_error')},ensure_ascii=False));sys.exit(0 if r['selection'] or a.static_only else 1)
except Exception as e:print('ERROR:',e,file=sys.stderr);sys.exit(1)
