"""Explicitly approved, scoped, evidence-bound local memory. No arbitrary CSS or execution."""
import argparse,hashlib,json,os,sys,tempfile
from pathlib import Path
from critic_core import read,dump,sha,check_rows,summarize,improvement,patch,RECIPES,context,memory_match
from compete import canonical_hash,fingerprint
from render import render
from validate import validate

def inside(root,rel):
    p=(root/rel).resolve()
    if not p.is_relative_to(root.resolve()):raise ValueError('path escapes run directory')
    return p

def verified_attempt(report_path,index):
    root=Path(report_path).resolve().parent;r=read(report_path);doc=read(root/'source.json');validate(doc)
    if r['source_sha256']!=canonical_hash(doc):raise ValueError('source digest mismatch')
    if type(index) is not int or not 0<=index<len(r['attempts']):raise ValueError('invalid attempt index')
    a=r['attempts'][index];ctx=context(doc,a['variant'],r['goal'])
    if not a['accepted'] or a['context']!=ctx or a['recipe'] not in RECIPES:raise ValueError('not an accepted scoped recipe')
    paths=[];diags=[];evidence=[]
    for k in ('before','after'):
        html=inside(root,a[k+'_html']);ev=inside(root,a[k+'_evidence']);rows=read(ev)
        if sha(html)!=a[k+'_sha256'] or check_rows(rows,html,ev.parent)!='passed':raise ValueError('stale or failed evidence')
        diag=summarize(rows)
        if diag!=a[k]:raise ValueError('diagnostics mismatch')
        paths.append(html);diags.append(diag);evidence.append(sha(ev))
    before,after=[p.read_text(encoding='utf-8') for p in paths]
    # Only known renderer output with up to two earlier allowlisted patches may seed memory.
    base=render(doc,a['variant']);valid={base}
    for _ in range(2):valid|={patch(x,y) for x in tuple(valid) for y in RECIPES}
    if before not in valid or patch(before,a['recipe'])!=after or fingerprint(after)!=fingerprint(render(doc)) or not improvement(*diags):raise ValueError('recipe or improvement verification failed')
    return {'context':ctx,'recipe':a['recipe'],'source_sha256':r['source_sha256'],'report_sha256':sha(report_path),'evidence_sha256':evidence,'before':diags[0]['counts'],'after':diags[1]['counts'],'status':'approved'}

def approve(report,index,store):
    record=verified_attempt(report,index);record['id']=hashlib.sha256(json.dumps(record,sort_keys=True).encode()).hexdigest()[:20]
    store=Path(store);store.parent.mkdir(parents=True,exist_ok=True);db=read(store) if store.exists() else {'version':1,'entries':[]}
    if db.get('version')!=1 or not isinstance(db.get('entries'),list):raise ValueError('unsupported memory format')
    if not any(e['id']==record['id'] for e in db['entries']):db['entries'].append(record)
    write_store(store,db);return record

def write_store(store,db):
    store=Path(store);fd,path=tempfile.mkstemp(dir=store.parent,prefix='.memory-');os.close(fd)
    try:dump(path,db);os.replace(path,store)
    finally:Path(path).unlink(missing_ok=True)

def revoke(store,id):
    db=read(store);rows=[e for e in db['entries'] if e['id']==id]
    if len(rows)!=1:raise ValueError('unknown memory id')
    rows[0]['status']='revoked';write_store(store,db);return rows[0]

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--store',required=True);s=p.add_subparsers(dest='cmd',required=True);a=s.add_parser('approve');a.add_argument('report');a.add_argument('--attempt',required=True,type=int);b=s.add_parser('list');c=s.add_parser('revoke');c.add_argument('id');x=p.parse_args()
 try:
    result=approve(x.report,x.attempt,x.store) if x.cmd=='approve' else revoke(x.store,x.id) if x.cmd=='revoke' else read(x.store) if Path(x.store).exists() else {'version':1,'entries':[]};print(json.dumps(result,ensure_ascii=False,indent=2))
 except Exception as exc:print('ERROR:',exc,file=sys.stderr);sys.exit(1)
