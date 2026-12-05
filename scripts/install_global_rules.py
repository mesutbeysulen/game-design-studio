#!/usr/bin/env python3
"""Install the opt-in global rules without replacing existing instructions.
Uses CODEX_HOME when set; otherwise ~/.codex. Claude uses ~/.claude/CLAUDE.md.
Run with --apply to write; default is a dry run. No sudo or permission bypass.
"""
from pathlib import Path
import argparse
import json
import os
import re
import sys
import uuid

ROOT=Path(__file__).resolve().parents[1]
START='<!-- GAME_DESIGN_STUDIO_START -->'
END='<!-- GAME_DESIGN_STUDIO_END -->'

def merge(existing, rules):
    block=START+'\n'+rules.strip()+'\n'+END
    if existing.count(START)!=existing.count(END) or existing.count(START)>1:
        raise ValueError('Ambiguous or incomplete managed block; review the file manually')
    if START in existing:
        start=existing.index(START);end=existing.index(END)
        if end<start:raise ValueError('Managed block markers are reversed')
        return existing[:start]+block+existing[end+len(END):]
    return existing+('' if not existing else '\n' if existing.endswith('\n') else '\n\n')+block+'\n'

def install(path,rules,apply=False):
    path=Path(path)
    if path.is_symlink():raise ValueError(f'Refusing to replace a symlink: {path}')
    old=path.read_text(encoding='utf-8') if path.exists() else ''
    new=merge(old,rules)
    result={'path':str(path),'status':'unchanged' if new==old else 'would-update'}
    if new==old or not apply:return result
    path.parent.mkdir(parents=True,exist_ok=True)
    backup=None
    if path.exists():
        backup=path.with_name(path.name+'.gds-backup-'+uuid.uuid4().hex[:8])
        with backup.open('x',encoding='utf-8') as f:f.write(old)
        os.chmod(backup,0o600)
    # Refuse concurrent changes instead of replacing newer user instructions.
    if (path.read_text(encoding='utf-8') if path.exists() else '')!=old:
        raise ValueError('Instructions changed during preparation; retry after review')
    with path.open('w',encoding='utf-8') as f:f.write(new)
    if path.read_text(encoding='utf-8')!=new:raise ValueError('Read-back verification failed')
    return {**result,'status':'updated','backup':str(backup) if backup else None}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--apply',action='store_true')
    ap.add_argument('--target',choices=['both','codex','claude'],default='both')
    args=ap.parse_args();rules=(ROOT/'templates/global-game-development-rules.md').read_text()
    codex=Path(os.environ.get('CODEX_HOME',str(Path.home()/'.codex')))
    targets=[]
    if args.target in ('both','codex'):
        override=codex/'AGENTS.override.md'
        targets.append(override if override.is_file() and override.read_text().strip() else codex/'AGENTS.md')
    if args.target in ('both','claude'):targets.append(Path.home()/'.claude/CLAUDE.md')
    results=[]
    for p in targets:
        try:results.append(install(p,rules,args.apply))
        except (OSError,ValueError) as e:results.append({'path':str(p),'status':'blocked','reason':str(e)})
    print(json.dumps(results,indent=2))
    return 1 if any(r['status']=='blocked' for r in results) else 0
if __name__=='__main__':sys.exit(main())
