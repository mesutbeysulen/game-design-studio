"""Run: blender --background <scene.blend> --python adapters/blender.py -- <report.json>
Read-only scene inventory. Does not save or modify the .blend source.
"""
import bpy, json, sys
from pathlib import Path
args=sys.argv[sys.argv.index('--')+1:]
if len(args)!=1:raise ValueError('Expected output JSON path')
out=Path(args[0])
if out.exists():raise ValueError('Report exists; choose a new path')
data={'blender_version':bpy.app.version_string,'objects':[{'name':o.name,'type':o.type,'scale':list(o.scale),'dimensions':list(o.dimensions)} for o in bpy.data.objects],'armatures':[{'name':a.name,'bones':len(a.bones)} for a in bpy.data.armatures],'actions':[a.name for a in bpy.data.actions],'status':'inventory-only; deformation and runtime import review required'}
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(data,indent=2))
