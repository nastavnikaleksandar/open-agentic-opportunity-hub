#!/usr/bin/env python3
"""Refresh the public opportunity snapshot from the local AI Workbench.

No model inference, account login, submission, wallet signing or spending occurs.
"""
from __future__ import annotations
import argparse, hashlib, json, os, shutil, subprocess, sys, tempfile, time
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
WORKBENCH=ROOT.parent/"autonomous-ai-workbench"
DB=WORKBENCH/"data/workbench.sqlite3"
OUT=ROOT/"data/opportunities.json"
NODE=shutil.which("node") or "/mnt/ADATA/AI/runtime/node-v22.24.0/bin/node"
BUILDER=ROOT/"scripts/build_network.mjs"
HOCON=ROOT/"opportunity_hub.hocon"
MANIFEST=ROOT/"agent-manifest.json"

def run(label,cmd,cwd,timeout=120):
    started=time.time()
    p=subprocess.run(cmd,cwd=cwd,capture_output=True,text=True,timeout=timeout)
    return {"step":label,"command":cmd,"returncode":p.returncode,"duration_seconds":round(time.time()-started,2),"stdout":p.stdout[-6000:],"stderr":p.stderr[-3000:]}

def validate(data):
    rows=data.get("opportunities")
    counts=data.get("counts") or {}
    if not isinstance(rows,list):raise ValueError("Snapshot opportunities must be a list")
    if counts.get("total")!=len(rows):raise ValueError("Snapshot total count does not match rows")
    verified=[x for x in rows if x.get("verification_status")=="verified" and x.get("accepting_submissions")]
    unverified=[x for x in rows if x.get("verification_status")!="verified"]
    if len(verified)+len(unverified)!=len(rows):raise ValueError("Snapshot contains a verified but closed or otherwise unclassified listing")
    if counts.get("verified_open")!=len(verified):raise ValueError("Verified-open count does not match rows")
    if counts.get("unverified_discoveries")!=len(unverified):raise ValueError("Unverified count does not match rows")
    for x in unverified:
        if x.get("accepting_submissions"):raise ValueError(f"Unverified listing marked open: {x.get('id')}")
    for x in verified:
        if x.get("entry_fee_status")!="free" or x.get("entry_fee_usd") not in (0,0.0):raise ValueError(f"Verified-open listing does not have a confirmed zero entry fee: {x.get('id')}")
        if x.get("funding_required") is not False:raise ValueError(f"Verified-open listing requires or has unknown funding: {x.get('id')}")
        if x.get("work_available") is not True:raise ValueError(f"Verified-open listing has no confirmed available work: {x.get('id')}")
        if x.get("source_open") is not True:raise ValueError(f"Official source does not confirm the listing is open: {x.get('id')}")
        if not x.get("official_source_url"):raise ValueError(f"Verified-open listing lacks an official source URL: {x.get('id')}")
        deadline=x.get("deadline")
        try:deadline_dt=datetime.fromisoformat(str(deadline).replace("Z","+00:00"))
        except Exception:raise ValueError(f"Verified-open listing has no valid deadline: {x.get('id')}")
        if deadline_dt.tzinfo is None or deadline_dt<=datetime.now(timezone.utc):raise ValueError(f"Verified-open listing deadline is missing timezone or has expired: {x.get('id')}")
    text=json.dumps(data,ensure_ascii=False).lower()
    if any(term in text for term in ["begin private key","seed_phrase","private_key"]):raise ValueError("Sensitive wallet material detected in public snapshot")
    return {"total":len(rows),"verified_open":len(verified),"unverified":len(unverified)}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--scan",action="store_true",help="Run public Make.fun and RSS scans before exporting. Without this flag, export the current DB only.")
    ap.add_argument("--skip-network-build",action="store_true",help="Do not rebuild the static agent network after export.")
    args=ap.parse_args()
    if not DB.is_file():raise SystemExit(f"Workbench database not found: {DB}")
    (ROOT/"runs").mkdir(exist_ok=True)
    report={"started_at":time.strftime("%Y-%m-%dT%H:%M:%S%z"),"scan_requested":args.scan,"steps":[]}
    py=sys.executable
    if args.scan:
        for label,cmd in [
            ("scan_makefun",[py,"-m","agentlab.cli","scan-makefun","--limit","200"]),
            ("scan_public_feeds",[py,"-m","agentlab.cli","scan-feeds"]),
            ("rank",[py,"-m","agentlab.cli","rank","--quiet"]),
        ]:
            result=run(label,cmd,WORKBENCH,timeout=180);report["steps"].append(result)
            if result["returncode"]!=0:
                report["status"]="failed";report["failed_step"]=label;break
        if report.get("status")=="failed":
            write_report(report);return 1
    fd,tmpname=tempfile.mkstemp(prefix="opportunities-",suffix=".json",dir=ROOT/"data");os.close(fd);tmp=Path(tmpname)
    try:
        result=run("export_snapshot",[py,"scripts/export_public_snapshot.py","--db",str(DB),"--out",str(tmp)],ROOT,timeout=90);report["steps"].append(result)
        if result["returncode"]!=0:raise RuntimeError("Snapshot export failed")
        data=json.loads(tmp.read_text(encoding="utf-8"));counts=validate(data)
        os.replace(tmp,OUT)
        report["snapshot"]={"path":str(OUT.relative_to(ROOT)),"sha256":hashlib.sha256(OUT.read_bytes()).hexdigest(),**counts}
    finally:
        if tmp.exists():tmp.unlink()
    if not args.skip_network_build:
        result=run("build_network",[NODE,str(BUILDER),str(HOCON),"--manifest",str(MANIFEST)],ROOT,timeout=90);report["steps"].append(result)
        if result["returncode"]!=0:report["status"]="failed";report["failed_step"]="build_network";write_report(report);return 1
    report["status"]="ok";write_report(report);return 0

def write_report(report):
    report["finished_at"]=time.strftime("%Y-%m-%dT%H:%M:%S%z")
    path=ROOT/"runs"/("market-refresh-"+time.strftime("%Y%m%dT%H%M%S")+".json")
    path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=="__main__":raise SystemExit(main())
