#!/usr/bin/env python3
"""Export only public, non-secret opportunity metadata from the local Workbench DB."""
import argparse,sqlite3,json
from pathlib import Path
from datetime import datetime,timezone
p=argparse.ArgumentParser();p.add_argument('--db',default='../autonomous-ai-workbench/data/workbench.sqlite3');p.add_argument('--out',default='data/opportunities.json');a=p.parse_args()
con=sqlite3.connect(a.db);con.row_factory=sqlite3.Row;items=[]
for r in con.execute('SELECT * FROM opportunities'):
 d=dict(r)
 try:req=json.loads(d.get('requirements_json') or '{}')
 except Exception:req={}
 status=req.get('verification_status') or ('platform_checked' if d.get('source')=='make.fun public API' else 'unverified');kind=req.get('source_type') or ('makefun' if d.get('source')=='make.fun public API' else ('rss' if str(d.get('source','')).endswith('/feed.xml') else 'manual'))
 closed=any(isinstance(x,dict) and x.get('check')=='competition_open' and x.get('applies') is True for x in req.get('checks',[]));source_open=bool(d.get('accepting_submissions')) and not closed;opened=source_open and status=='verified'
 if not ((status=='verified' and opened) or kind in {'rss','github_issue'}):continue
 pre=req.get('prerequisites',{});accounts=[x.get('name','External account') for x in pre.get('accounts',[]) if isinstance(x,dict) and x.get('required')] if isinstance(pre,dict) else []
 items.append({'id':str(d['id']),'title':d['title'],'url':d['url'],'source':d['source'],'source_type':kind,'verification_status':('verified' if status=='verified' else 'unverified'),'verification_detail':status,'reward':d.get('reward'),'currency':d.get('currency'),'deadline':d.get('deadline'),'description':(d.get('description') or '')[:1600],'category':d.get('category'),'submission_count':d.get('submission_count'),'entry_fee_usd':d.get('entry_fee_usd'),'entry_fee_status':'free' if d.get('entry_fee_usd')==0 else ('paid' if d.get('entry_fee_usd') is not None else 'unknown'),'accepting_submissions':opened,'source_open':source_open,'funding_required':bool(d.get('funding_required')),'work_available':bool(d.get('work_available')),'work_note':d.get('work_note'),'required_accounts':accounts,'deliverables':req.get('deliverables',[]),'official_source_url':req.get('official_source_url'),'official_rules_url':req.get('official_rules_url'),'eligibility':req.get('eligibility'),'notes':req.get('notes'),'score':d.get('score',0)})
items.sort(key=lambda x:(x['verification_status']=='verified',x['score'] or 0),reverse=True)
out={'generated_at':datetime.now(timezone.utc).isoformat(),'counts':{'verified_open':sum(x['verification_status']=='verified' and x['accepting_submissions'] for x in items),'unverified_discoveries':sum(x['verification_status']!='verified' for x in items),'total':len(items)},'sources':[{'name':'Devpost','verification':'official event page and rules'},{'name':'GTM Hackathons','verification':'discovery only; verify official event page'},{'name':'Bounty Radar','verification':'discovery only; verify issue and escrow'},{'name':'make.fun','verification':'competition detail and requirements checks'}],'opportunities':items}
p=Path(a.out);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(out['counts']))
