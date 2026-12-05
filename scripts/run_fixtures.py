#!/usr/bin/env python3
"""Run three labeled fixtures. --capture requires a functional display.
Report location must be outside a previously populated report directory.
"""
import argparse,json,shutil,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--capture',action='store_true');ap.add_argument('--out',required=True);a=ap.parse_args()
 out=Path(a.out).resolve()
 if out.exists():raise SystemExit('Report directory exists; choose a new path')
 out.mkdir(parents=True)
 if not shutil.which('godot'):
  (out/'results.json').write_text(json.dumps({'status':'blocked','reason':'Godot executable unavailable'}));return 2
 results=[]
 for name in ['fighter','puzzle','arcade']:
  project=ROOT/'examples'/name
  cmd=['godot']+([] if a.capture else ['--headless'])+['--path',str(project),'--log-file',str(out/f'{name}.log')]
  if a.capture:cmd+=['--','--capture']
  try:
   p=subprocess.run(cmd,capture_output=True,text=True,timeout=20)
   passed=p.returncode==0 and f'GDS_FIXTURE_PASS {name}' in p.stdout and 'SCRIPT ERROR' not in p.stderr
   results.append({'fixture':name,'mode':'viewport' if a.capture else 'logic','passed':passed,'exit':p.returncode,'stdout':p.stdout,'stderr':p.stderr})
  except subprocess.TimeoutExpired as e:results.append({'fixture':name,'passed':False,'status':'blocked','reason':'engine timed out','stdout':str(e.stdout),'stderr':str(e.stderr)})
 (out/'results.json').write_text(json.dumps(results,indent=2))
 print(json.dumps(results,indent=2));return 0 if all(r['passed'] for r in results) else 1
if __name__=='__main__':sys.exit(main())
