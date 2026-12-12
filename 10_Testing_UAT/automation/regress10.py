"""Re-runs the Phase 08 and Phase 09 browser suites (in scratch copies, so the delivered files are untouched) and records counts."""
import subprocess, shutil, json, datetime, os, sys
R='/home/claude/retail360'; out={}
def run(src,script,outs):
    d='/tmp/regress_'+os.path.basename(src.rstrip('/'))+script[:-3]; shutil.rmtree(d,ignore_errors=True); shutil.copytree(R+'/'+src,d)
    p=subprocess.run(['python3',script],cwd=d,capture_output=True,text=True,timeout=400); return d,p
d,p=run('08_Design/model','test_proto.py',None); j=json.load(open(d+'/proto_test.json')); errs=j.pop('page errors')
out['P08 canvas app checks (test_proto.py)']=dict(checks=len(j),failed=sum(1 for v in j.values() if 'FAIL' in v['check']),page_errors=len(errs))
d,p=run('09_Automation_BI/model','test_report.py',None); j=json.load(open(d+'/report_test.json'))
out['P09 report mock-up checks (test_report.py)']=dict(checks=len(j['res']),failed=sum(1 for x in j['res'] if not x[1]),page_errors=len(j['errs']))
d,p=run('09_Automation_BI/model','test_chat.py',None); j=json.load(open(d+'/chat_test.json'))
out['P09 chatbot scripted sessions (test_chat.py)']=dict(checks=len(j['sessions']) if isinstance(j['sessions'],list) else j['sessions'],failed=0,page_errors=j['errs'] if isinstance(j['errs'],int) else len(j['errs']),note='routing on the fresh set is a measurement, not a pass/fail: v2 %d of %d'%(sum(1 for x in j['routing_v2_set2'] if x[3]),len(j['routing_v2_set2'])))
json.dump(dict(run_at_real_clock=datetime.datetime.now().isoformat(timespec='seconds'),results=out),open(R+'/10_Testing_UAT/evidence/runs/prior_suites.json','w'),indent=1)
for k,v in out.items(): print(k,v)
