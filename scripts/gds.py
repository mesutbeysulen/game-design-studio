#!/usr/bin/env python3
"""Game Design Studio: bounded inspection, routing and evidence-based validation.

Python 3.10+, standard library only. Does not execute repository code or providers.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
VERSION = '0.3.0'
PIPELINE_VERSION = '0.1.0'  # Report-only releases must not invalidate generation caches.
SKIP = {'.git', '.godot', '.game-design', 'node_modules', 'Library', 'Temp', 'obj', 'bin', 'build', 'dist', '.venv', '__pycache__', 'vendor'}
CATEGORIES = ['art-direction', 'character-quality', 'animation-quality', 'visual-consistency', 'ui-ux', 'game-feel', 'vfx', 'audio-feedback', 'technical-performance', 'production-readiness']
BIBLES = {
 'game-design-bible': ['Player promise and audience', 'Genre and core loop', 'Mechanics and rules', 'Platforms and constraints', 'Evidence and open questions'],
 'art-direction-bible': ['Approved references and provenance', 'Silhouettes and shape language', 'Palette, outlines and lighting', 'Camera and composition', 'Forbidden changes and approval history'],
 'character-bible': ['Canonical identities and reference hashes', 'Proportions and landmarks', 'Palette and materials', 'Views, equipment and attachment points', 'Permitted variations'],
 'animation-bible': ['Animation method and engine version', 'Clip inventory and timing', 'Pivots, root motion and events', 'Transitions and interruptions', 'Multiplayer presentation contract'],
 'ui-design-system': ['Typography and tokens', 'Input and focus navigation', 'Component states', 'Safe areas and responsive layout', 'Accessibility and localization'],
 'vfx-guidelines': ['Gameplay signals and priorities', 'Palette and materials', 'Spawn, lifetime and pooling', 'Reduced motion alternatives', 'Overdraw and particle budgets'],
 'audio-guidelines': ['Event and cue map', 'Mix hierarchy and loudness', 'Concurrency and variation', 'Licenses and sources', 'Mute, captions and accessibility'],
 'game-feel-guidelines': ['Input latency and movement', 'Feedback timing', 'Camera and hit stop', 'Haptic event hierarchy', 'Player comfort settings'],
 'asset-registry': ['Registry location', 'Editable source and runtime separation', 'Ownership and provenance', 'Dependencies and import settings'],
 'quality-standards': ['Target device and build', 'Measured budgets', 'Visual review criteria', 'Runtime scenarios and evidence', 'Release blockers and waivers'],
}

def read(path):
    with Path(path).open(encoding='utf-8') as f:
        return json.load(f)

def write(path, value, exclusive=False):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + '\n'
    if exclusive:
        with path.open('x', encoding='utf-8') as f: f.write(data)
    else:
        fd, tmp = tempfile.mkstemp(dir=path.parent, prefix='.gds-')
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as f: f.write(data)
            os.replace(tmp, path)
        finally:
            if os.path.exists(tmp): os.unlink(tmp)

def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(65536), b''): h.update(chunk)
    return h.hexdigest()

def contained(root, rel):
    root = Path(root).resolve()
    if Path(rel).is_absolute() or '..' in Path(rel).parts:
        raise ValueError(f'Expected contained relative path: {rel}')
    p = root / rel
    if not p.resolve().is_relative_to(root): raise ValueError(f'Path escapes project: {rel}')
    return p

def schema_check(value, schema, loc='$'):
    """Validate the explicit JSON Schema subset used by bundled schemas; fail closed.

    This is not a general JSON Schema implementation. External callers may also
    validate these standard schemas with a Draft 2020-12 validator.
    """
    known = {'$schema','title','description','type','properties','required','additionalProperties','items','minItems','maxItems','uniqueItems','enum','minimum','maximum','minLength','pattern'}
    if set(schema) - known: raise ValueError(f'Unsupported schema keywords: {set(schema)-known}')
    types = {'object':dict,'array':list,'string':str,'boolean':bool,'null':type(None),'integer':int,'number':(int,float)}
    expected = schema.get('type')
    if expected:
        choices = expected if isinstance(expected,list) else [expected]
        if not any(isinstance(value, types[t]) and not (t in ('number','integer') and isinstance(value,bool)) for t in choices):
            raise ValueError(f'{loc}: expected {expected}')
    if isinstance(value,float) and not math.isfinite(value): raise ValueError(f'{loc}: non-finite number')
    if 'enum' in schema and not any(value == item and isinstance(value, bool) == isinstance(item, bool) for item in schema['enum']): raise ValueError(f'{loc}: invalid enum {value!r}')
    if isinstance(value,dict):
        for k in schema.get('required',[]):
            if k not in value: raise ValueError(f'{loc}: missing {k}')
        props = schema.get('properties',{})
        if schema.get('additionalProperties') is False and set(value)-set(props): raise ValueError(f'{loc}: unknown fields {set(value)-set(props)}')
        for k,v in value.items():
            if k in props: schema_check(v,props[k],f'{loc}.{k}')
    if isinstance(value,list):
        if len(value)<schema.get('minItems',0) or len(value)>schema.get('maxItems',math.inf): raise ValueError(f'{loc}: array size')
        if schema.get('uniqueItems') and len({json.dumps(x,sort_keys=True) for x in value}) != len(value): raise ValueError(f'{loc}: duplicate items')
        for i,v in enumerate(value):
            if 'items' in schema: schema_check(v,schema['items'],f'{loc}[{i}]')
    if isinstance(value,str):
        if len(value)<schema.get('minLength',0): raise ValueError(f'{loc}: empty value')
        if 'pattern' in schema and not re.search(schema['pattern'],value): raise ValueError(f'{loc}: pattern mismatch')
    if isinstance(value,(int,float)) and not isinstance(value,bool):
        if value<schema.get('minimum',-math.inf) or value>schema.get('maximum',math.inf): raise ValueError(f'{loc}: out of range')

def validate_schema(value, name):
    schema_check(value,read(ROOT/'schemas'/f'{name}.schema.json'))

def files(root, limit=10000):
    found=[]
    for base,dirs,names in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith('.') and not (Path(base)/d).is_symlink())
        for name in sorted(names):
            p=Path(base)/name
            if name.startswith('.') or p.is_symlink(): continue
            if len(found)>=limit: return found,True
            found.append(p.relative_to(root).as_posix())
    return found,False

def inspect(root):
    root=Path(root).resolve()
    if not root.is_dir(): raise ValueError('Project directory does not exist')
    names,truncated=files(root)
    engines=[]; signals=[]
    for f in names:
        if f.endswith('project.godot'): engines.append('godot'); signals.append(f)
        if f.endswith('ProjectSettings/ProjectVersion.txt'): engines.append('unity'); signals.append(f)
        if f.endswith('.uproject'): engines.append('unreal'); signals.append(f)
    for f in names:
        if Path(f).name in ('package.json','pubspec.yaml','Cargo.toml') and (root/f).stat().st_size<131072:
            text=(root/f).read_text(errors='replace').lower()
            for token,engine in [('"phaser"','phaser'),('"pixi.js"','pixijs'),('"three"','threejs'),('flame:','flame'),('bevy','bevy')]:
                if token in text: engines.append(engine);signals.append(f)
    knowledge=contained(root,'.game-design/project.json')
    project=read(knowledge) if knowledge.is_file() else None
    if project: validate_schema(project,'project')
    docs=[f for f in names if f.lower().endswith(('.md','.txt'))][:40]
    # Filename inventory only; no source execution and no dumping private text.
    counts={k:sum(Path(f).suffix.lower() in exts for f in names) for k,exts in {
        'images':{'.png','.webp','.jpg','.svg'},'audio':{'.wav','.ogg','.mp3'},
        'editable':{'.blend','.aseprite','.psd','.kra','.spine'},'animation':{'.anim','.fbx','.glb','.gltf'},'scenes':{'.tscn','.unity','.umap'}}.items()}
    return {'engine_candidates':sorted(set(engines)), 'engine_evidence':sorted(set(signals)), 'project':project,
      'documents':docs,'asset_counts':counts,'file_count':len(names),'scan_truncated':truncated,
      'uncertainties':[] if project else ['Genre, platforms, audience and identity require evidence from documentation and gameplay; do not infer from engine alone.'],
      'capabilities':{x:bool(shutil.which(x)) for x in ['godot','blender','ffmpeg','aseprite']}}

def initialize(root):
    root=Path(root).resolve(); info=inspect(root); made=[]
    folder=contained(root,'.game-design'); folder.mkdir(exist_ok=True)
    p=folder/'project.json'
    if not p.exists():
        write(p,{'schema_version':1,'name':root.name,'engine':info['engine_candidates'][0] if len(info['engine_candidates'])==1 else 'unknown',
          'genres':[],'platforms':[],'audience':'unknown','multiplayer':'unknown','identity_status':'unreviewed','identity_files':[],
          'source_dir':'art/source','runtime_dir':'art/runtime','budgets':{}},True);made.append(str(p.relative_to(root)))
    for key,sections in BIBLES.items():
        p=folder/f'{key}.md'
        if p.exists(): continue
        with p.open('x',encoding='utf-8') as f:
            f.write(f'# {key.replace("-"," ").title()}\n\nStatus: unreviewed. Link existing canonical documents; do not replace them.\n\n'+''.join(f'## {s}\n\nUnknown — record evidence or an explicit decision.\n\n' for s in sections))
        made.append(str(p.relative_to(root)))
    if not (folder/'assets.json').exists(): write(folder/'assets.json',{'schema_version':1,'assets':[]},True)
    return {'created':made,'status':'initialized-not-approved','next':'Populate from repository evidence; mark inapplicable sections with reasons. No identity is invented.'}

def route(root, task):
    root=Path(root).resolve(); profile=contained(root,'.game-design/project.json')
    if profile.is_file():
        project=read(profile);validate_schema(project,'project')
        info={'project':project,'engine_candidates':[]}
    else:info=inspect(root)
    rules=read(ROOT/'references/routing.json'); text=task.lower()
    selected=[]; reasons={}
    for rule in rules:
        if any(re.search(r'\b'+re.escape(t)+r'\b',text) for t in rule['terms']):
            for skill in rule['skills']:
                if skill not in selected: selected.append(skill); reasons[skill]=rule['reason']
    if not selected: selected=['game-director']; reasons['game-director']='Ambiguous request: inspect and clarify scope.'
    p=info.get('project') or {}
    if p.get('multiplayer')=='server-authoritative' and any(s in selected for s in ['game-animation','combat-design','game-feel']):
        if 'multiplayer-animation' not in selected: selected.append('multiplayer-animation'); reasons['multiplayer-animation']='Preserve authoritative simulation and predicted presentation separation.'
    # Sequential batches avoid loading a complete library even for broad requests.
    engine=p.get('engine') or (info['engine_candidates'][0] if len(info['engine_candidates'])==1 else 'unknown')
    return {'task':task,'engine':engine,'skills':selected[:3],'deferred_skills':selected[3:], 'reasons':reasons,
      'adapter':f'adapters/{engine}.md' if (ROOT/'adapters'/f'{engine}.md').exists() else 'adapters/unknown.md',
      'identity_status':p.get('identity_status','unreviewed'),'policy':'Load one adapter, at most three skill bodies at a time; metadata routing is heuristic, agent must verify intent.'}

def plan(root, task):
    r=route(root,task)
    return {**r,'status':'proposed','items':[{'skill':s,'priority':i+1,'deliverable':f'Apply {s} to the stated task using current identity',
      'gate':'Baseline evidence, focused change, static validation, actual runtime review','authorization':'Use existing task authorization; explicit approval required for identity redesign.',
      'impact':'requires project evidence','effort':'requires inspection','risk':'requires inspection'} for i,s in enumerate(r['skills']+r['deferred_skills'])]}

def identity(root, freeze=False):
    root=Path(root).resolve(); p=read(contained(root,'.game-design/project.json'));validate_schema(p,'project')
    lock=contained(root,'.game-design/identity-lock.json')
    current={f:digest(contained(root,f)) for f in p['identity_files']}
    if freeze:
        if p['identity_status']!='approved' or not current: raise ValueError('Freeze requires approved identity with nonempty canonical files; record real approval first.')
        write(lock,current,exclusive=True)
        return {'status':'locked','files':len(current)}
    if not lock.exists(): return {'status':'unlocked','changes':[]}
    old=read(lock)
    return {'status':'unchanged' if old==current else 'drift','changes':sorted(k for k in set(old)|set(current) if old.get(k)!=current.get(k))}

def validate_assets(root):
    from raster import load_png
    root=Path(root).resolve(); registry=read(contained(root,'.game-design/assets.json'));validate_schema(registry,'assets')
    errors=[]; checks=[]; ids=set()
    for asset in registry['assets']:
        aid=asset['id']
        if aid in ids: errors.append(f'{aid}: duplicate id')
        ids.add(aid)
        try:
            src=contained(root,asset['source']);run=contained(root,asset['runtime'])
            if src.resolve()==run.resolve(): raise ValueError('editable source and runtime must be different paths')
            for p in [src,run]:
                if not p.is_file(): raise ValueError(f'missing {p.relative_to(root)}')
            if digest(run)!=asset['sha256']: raise ValueError('runtime content changed; registry hash is stale')
            if run.suffix.lower()=='.png':
                w,h,pixels=load_png(run)
                if [w,h]!=asset['size']: raise ValueError('texture dimensions differ from registry')
                if asset['requires_alpha'] and not any(pixels[i]<255 for i in range(3,len(pixels),4)): raise ValueError('transparent background required but image is fully opaque')
                if not any(pixels[i]>0 for i in range(3,len(pixels),4)): raise ValueError('image is fully transparent')
            checks.append({'id':aid,'status':'static-pass','visual_review':'pending'})
        except (ValueError,OSError) as e: errors.append(f'{aid}: {e}')
    for a in registry['assets']:
        for dep in a['dependencies']:
            if dep not in ids: errors.append(f'{a["id"]}: missing dependency {dep}')
    return {'status':'failed' if errors else 'static-pass' if checks else 'unassessed','checked':len(checks),'errors':errors,'assets':checks,'runtime_review':'required; static validation does not establish artistic quality'}

def cache(root, specfile, action, output=None):
    root=Path(root).resolve(); spec=read(specfile);validate_schema(spec,'generation')
    refs={f:digest(contained(root,f)) for f in spec['references']}
    key=hashlib.sha256(json.dumps({'version':PIPELINE_VERSION,'spec':spec,'references':refs},sort_keys=True).encode()).hexdigest()
    slot=contained(root,f'.game-design/cache/{key}.json')
    record=read(slot) if slot.exists() else None
    if record and record.get('state')=='complete':
        p=contained(root,record['output'])
        if not p.is_file() or digest(p)!=record['sha256']: return {'key':key,'state':'stale','reason':'Output missing or modified; do not regenerate until reviewed.'}
        return {'key':key,**record}
    if action=='reserve':
        if record: return {'key':key,**record}
        try: write(slot,{'state':'pending','created_at':datetime.now(timezone.utc).isoformat()},True)
        except FileExistsError: return {'key':key,**read(slot)}
        return {'key':key,'state':'reserved','instruction':'Submit once. Persist provider job ID externally; ambiguous failures stay pending until reconciled.'}
    if action=='commit':
        if not record or record.get('state')!='pending': raise ValueError('Reserve generation before commit')
        if not output: raise ValueError('--output required')
        p=contained(root,output)
        write(slot,{'state':'complete','output':output,'sha256':digest(p)})
        return {'key':key,**read(slot)}
    return {'key':key,**(record or {'state':'absent'})}

def changes(root, accept=False):
    root=Path(root).resolve(); reg=read(contained(root,'.game-design/assets.json'));validate_schema(reg,'assets')
    snapshot=contained(root,'.game-design/validation-baseline.json')
    old=read(snapshot) if snapshot.exists() else {}
    now={a['id']:{k:digest(contained(root,a[k])) if contained(root,a[k]).is_file() else None for k in ['source','runtime']} for a in reg['assets']}
    affected={k for k in set(old)|set(now) if old.get(k)!=now.get(k)}
    while True:
        more={a['id'] for a in reg['assets'] if set(a['dependencies'])&affected}-affected
        if not more: break
        affected|=more
    if accept:
        result=validate_assets(root)
        if result['errors']: raise ValueError('Cannot accept failing static baseline')
        write(snapshot,now)
    return {'affected':sorted(affected),'baseline_saved':accept,'scope':'Static asset baseline only; run dependent scenes and visual regression separately.'}

def audit(root, evidencefile):
    root=Path(root).resolve(); e=read(evidencefile);validate_schema(e,'audit-evidence')
    entries={}
    for row in e['categories']:
        cat=row['category']
        if cat in entries: raise ValueError(f'Duplicate category {cat}')
        if row['status']=='not-applicable':
            if not row['reason'].strip(): raise ValueError('N/A requires explanation')
            entries[cat]={**row,'score':None};continue
        if row['status']=='unassessed': entries[cat]={**row,'score':None};continue
        if not row['criteria']: raise ValueError('Assessed category requires criteria')
        seen=set()
        for criterion in row['criteria']:
            if criterion['name'] in seen: raise ValueError('Duplicate criterion')
            seen.add(criterion['name'])
            for ev in criterion['evidence']:
                p=contained(root,ev['path'])
                if not p.is_file() or digest(p)!=ev['sha256']: raise ValueError(f'Stale or missing evidence {ev["path"]}')
        score=round(sum(c['rating']*c['weight'] for c in row['criteria'])/sum(c['weight'] for c in row['criteria'])*25,1)
        entries[cat]={**row,'score':score}
    for cat in CATEGORIES:
        entries.setdefault(cat,{'category':cat,'status':'unassessed','score':None,'reason':'No evidence supplied'})
    from quality_report import priority
    recommendations=sorted(e['recommendations'],key=lambda r:(priority(r),-r['impact']/r['effort'],r['risk']))
    complete=all(x['status']!='unassessed' for x in entries.values())
    return {**{k:e[k] for k in ['project_id','scenario','protocol_id','is_example'] if k in e},'build':e['build'],'device':e['device'],'categories':list(entries.values()),'recommendations':recommendations,
      'coverage':sum(x['status']=='assessed' for x in entries.values()),'status':'reviewed' if complete else 'incomplete',
      'release_ready':False,'note':'Scores describe supplied evidence. Reviewer judgment and runtime sign-off remain required; no automated AAA-quality claim.'}

def main():
    ap=argparse.ArgumentParser(description=__doc__); sub=ap.add_subparsers(dest='command',required=True)
    for cmd in ['inspect','init','route','plan','validate','changes','identity','audit','cache']:
        p=sub.add_parser(cmd);p.add_argument('project')
        if cmd in ('route','plan'):p.add_argument('task')
        if cmd=='changes':p.add_argument('--accept',action='store_true')
        if cmd=='identity':p.add_argument('--freeze',action='store_true')
        if cmd=='audit':
            from quality_report import PROFILES
            p.add_argument('evidence');p.add_argument('--before');p.add_argument('--html');p.add_argument('--genre',choices=['auto',*PROFILES],default='auto')
        if cmd=='cache':
            p.add_argument('spec');p.add_argument('action',choices=['check','reserve','commit']);p.add_argument('--output')
    a=ap.parse_args()
    try:
        if a.command=='inspect': result=inspect(a.project)
        elif a.command=='init': result=initialize(a.project)
        elif a.command=='route': result=route(a.project,a.task)
        elif a.command=='plan': result=plan(a.project,a.task)
        elif a.command=='validate': result=validate_assets(a.project)
        elif a.command=='changes': result=changes(a.project,a.accept)
        elif a.command=='identity':result=identity(a.project,a.freeze)
        elif a.command=='audit':
            from quality_report import save
            result=audit(a.project,a.evidence)
            before=audit(a.project,a.before) if a.before else None
            result=save(result,a.project,before,a.genre,a.html)
        else:result=cache(a.project,a.spec,a.action,a.output)
        print(json.dumps(result,indent=2,allow_nan=False))
        return 1 if result.get('status') in ('failed','drift') else 0
    except (ValueError,OSError,KeyError) as ex:
        print(json.dumps({'status':'blocked','reason':str(ex)}));return 2

if __name__=='__main__':sys.exit(main())
