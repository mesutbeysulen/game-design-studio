#!/usr/bin/env python3
"""Create a deterministic single-plugin archive, outside the plugin directory."""
import argparse,hashlib,json,zipfile
from pathlib import Path
from check_package import check,ROOT,package_files
SKIP={'.git','.godot','__pycache__','.venv','.DS_Store'}
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('output');a=ap.parse_args();out=Path(a.output).resolve()
 if out.is_relative_to(ROOT):raise SystemExit('Archive must be outside plugin root')
 result=check()
 if result['errors']:raise SystemExit(json.dumps(result))
 if out.exists():raise SystemExit('Archive exists; choose a new output name')
 out.parent.mkdir(parents=True,exist_ok=True)
 count=0
 with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED) as z:
  for p in sorted(package_files(ROOT)):
   rel=p.relative_to(ROOT)
   if set(rel.parts)&SKIP or p.suffix=='.pyc' or not p.is_file():continue
   if p.is_symlink():raise SystemExit(f'Symlink not allowed: {rel}')
   info=zipfile.ZipInfo('game-design-studio/'+rel.as_posix(),date_time=(2026,12,6,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o644<<16
   z.writestr(info,p.read_bytes());count+=1
 with zipfile.ZipFile(out) as z:
  assert z.testzip() is None
  names=z.namelist()
  assert len([x for x in names if x.endswith('/SKILL.md')])==len(json.loads((ROOT/'references/skill-catalog.json').read_text()))
  for p in ['plugin.json','.claude-plugin/plugin.json','.codex-plugin/plugin.json']:json.loads(z.read('game-design-studio/'+p))
 print(json.dumps({'archive':str(out),'files':count,'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'bytes':out.stat().st_size},indent=2))
if __name__=='__main__':main()
