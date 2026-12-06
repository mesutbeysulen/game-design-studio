#!/usr/bin/env python3
"""Package-specific checks; complements, does not replace host validation."""
from pathlib import Path
import json
import os
import re
import sys
ROOT=Path(__file__).resolve().parents[1]

def package_files(root):
    for directory, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = [d for d in dirs if d not in {".git", ".godot", "__pycache__", ".venv"}]
        for name in names:
            yield Path(directory)/name
        for name in dirs:
            if (Path(directory)/name).is_symlink(): yield Path(directory)/name

def check(root=ROOT):
    root=Path(root);errors=[]
    manifests=[json.loads((root/p).read_text()) for p in ['plugin.json','.codex-plugin/plugin.json','.claude-plugin/plugin.json']]
    if manifests[0].get('$schema')!='https://agent-plugins.org/schemas/1.0.0/plugin.schema.json':errors.append('Portable schema declaration missing')
    for k in ['name','version','license']:
        if len({m.get(k) for m in manifests})!=1:errors.append(f'Manifest drift: {k}')
    if not re.fullmatch(r'\d+\.\d+\.\d+',manifests[0]['version']):errors.append('Version must be strict semver')
    if len(manifests[0]['extensions']['com.openai']['interface']['shortDescription'])>30:errors.append('Subtitle exceeds 30 characters')
    names=[]
    required=['Purpose and triggers','Required inputs','Expected outputs','Execution workflow','Production practices and tool selection','Engine considerations','Quality gates and validation','Common failure patterns','Practical example','Definition of done']
    for p in sorted((root/'skills').glob('*/SKILL.md')):
        text=p.read_text();parts=text.split('---',2)
        if len(parts)!=3 or parts[0]:errors.append(f'{p}: bad frontmatter');continue
        fields={}
        for line in parts[1].strip().splitlines():
            k,v=line.split(':',1);fields[k]=v.strip()
        if fields.get('name')!=p.parent.name:errors.append(f'{p}: name mismatch')
        try:
            if not json.loads(fields['description']).strip():errors.append(f'{p}: blank description')
        except (KeyError,ValueError):errors.append(f'{p}: description must be quoted scalar')
        names.append(fields.get('name'))
        for heading in required:
            if f'## {heading}' not in text:errors.append(f'{p}: missing {heading}')
        if len(text.split())>950:errors.append(f'{p}: exceeds concise-body budget')
    expected=json.loads((root/'references/skill-catalog.json').read_text())
    if sorted(names)!=sorted(expected) or len(set(names))!=len(names):errors.append('Skill catalog mismatch')
    for rule in json.loads((root/'references/routing.json').read_text()):
        if not set(rule['skills'])<=set(names):errors.append('Routing references unknown skill')
    for p in package_files(root):
        if '.git' in p.parts or '.godot' in p.parts or '__pycache__' in p.parts:continue
        if p.is_symlink():errors.append(f'Symlink excluded from package: {p}')
        if p.suffix=='.json':
            try:json.loads(p.read_text())
            except (ValueError,UnicodeError):errors.append(f'Invalid JSON: {p}')
        if p.suffix=='.md':
            for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
                if '://' in link or link.startswith('#'):continue
                target=(p.parent/link.split('#')[0]).resolve()
                if not target.is_relative_to(root.resolve()) or not target.exists():errors.append(f'{p}: broken/escaping link {link}')
    return {'status':'failed' if errors else 'passed','skills':len(names),'errors':errors}
if __name__=='__main__':
    result=check();print(json.dumps(result,indent=2));sys.exit(bool(result['errors']))
