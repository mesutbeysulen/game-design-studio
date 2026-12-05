#!/usr/bin/env python3
"""Deterministic fixed-cell sprite atlas + HTML contact sheet/animation preview.
Not an image generator; consumes authored frames. No rotation or trimming.
"""
import argparse
import base64
import html
import json
import math
from pathlib import Path
import sys
from raster import load_png,save_png,MAX_PIXELS

def atlas(paths,out,columns=4,padding=2,fps=12):
    if not paths or columns<1 or padding<0 or not 0<fps<=240:raise ValueError('Invalid atlas configuration')
    if len(paths)>512:raise ValueError('Limit: 512 frames per atlas')
    frames=[load_png(p) for p in paths];w,h,_=frames[0]
    if any((a,b)!=(w,h) for a,b,_ in frames):raise ValueError('Frames must share a canvas; repair pivots/alignment before packing')
    if len({Path(p).stem for p in paths})!=len(paths):raise ValueError('Duplicate frame names')
    cols=min(columns,len(paths));rows=math.ceil(len(paths)/cols)
    aw,ah=cols*(w+padding*2),rows*(h+padding*2)
    if aw*ah>MAX_PIXELS:raise ValueError('Atlas exceeds inspection pixel budget; split by animation')
    pixels=bytearray(aw*ah*4);items=[]
    for i,(fw,fh,data) in enumerate(frames):
        x=(i%cols)*(w+2*padding)+padding;y=(i//cols)*(h+2*padding)+padding
        # Edge extrusion prevents linear-filter seams without altering the source.
        for dy in range(-padding,h+padding):
            sy=min(max(dy,0),h-1)
            for dx in range(-padding,w+padding):
                sx=min(max(dx,0),w-1);a=((y+dy)*aw+x+dx)*4;b=(sy*w+sx)*4
                pixels[a:a+4]=data[b:b+4]
        items.append({'name':Path(paths[i]).stem,'rect':[x,y,w,h],'duration_ms':1000/fps,'source_size':[w,h],'trimmed':False})
    out=Path(out)
    if out.exists() or out.with_suffix('.json').exists():raise ValueError('Output exists; choose a versioned output name')
    out.parent.mkdir(parents=True,exist_ok=True);save_png(out,aw,ah,pixels)
    meta={'format':'gds-atlas-v1','image':out.name,'size':[aw,ah],'origin':'top-left','padding':padding,'frames':items}
    out.with_suffix('.json').write_text(json.dumps(meta,indent=2)+'\n')
    return meta

def preview(paths,out,fps=12):
    if not paths or len(paths)>512 or not 0<fps<=240:raise ValueError('Invalid preview inputs')
    cards=[];urls=[]
    for p in paths:
        load_png(p)
        url='data:image/png;base64,'+base64.b64encode(Path(p).read_bytes()).decode();urls.append(url)
        cards.append(f'<figure><img src="{url}" alt="{html.escape(Path(p).name)}"><figcaption>{html.escape(Path(p).name)}</figcaption></figure>')
    # Self-contained report; no network calls or filesystem URLs.
    doc='''<!doctype html><html lang="en"><meta charset="utf-8"><title>Game Design Studio frame review</title>
<style>body{background:#19202d;color:#f8fafc;font:16px system-ui;padding:24px}main{display:flex;flex-wrap:wrap}figure{margin:8px}img{max-width:256px;image-rendering:pixelated;background:repeating-conic-gradient(#ccc 0% 25%,#fff 0% 50%) 50%/16px 16px}button{padding:12px}</style>
<h1>Frame review — human inspection required</h1><p>Check identity, ground contact, silhouette and loop continuity. This is not gameplay evidence.</p>
<button id="toggle">Play animation</button><p><img id="player" alt="Animation preview"></p><main>'''+''.join(cards)+'''</main><script>
const frames='''+json.dumps(urls)+''';let index=0,timer=null;const player=document.getElementById('player');player.src=frames[0];
document.getElementById('toggle').onclick=()=>{if(timer){clearInterval(timer);timer=null;}else{timer=setInterval(()=>{index=(index+1)%frames.length;player.src=frames[index]},'''+str(1000/fps)+''')}};
</script></html>'''
    out=Path(out)
    if out.exists():raise ValueError('Preview output exists')
    out.parent.mkdir(parents=True,exist_ok=True);out.write_text(doc,encoding='utf-8')
    return {'frames':len(paths),'path':str(out),'status':'preview-created-not-reviewed'}

def compare(before,after):
    w,h,a=load_png(before);w2,h2,b=load_png(after)
    if (w,h)!=(w2,h2):raise ValueError('Comparison requires equal dimensions and matching scene/camera')
    changed=sum(a[i:i+4]!=b[i:i+4] for i in range(0,len(a),4))
    return {'size':[w,h],'changed_pixels':changed,'changed_fraction':changed/(w*h),
      'mean_absolute_channel_error':sum(abs(x-y) for x,y in zip(a,b))/len(a),
      'status':'measured-difference','interpretation':'Pixel difference only; human review determines regressions or quality improvements.'}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('mode',choices=['atlas','preview','compare']);ap.add_argument('frames',nargs='+');ap.add_argument('--out');ap.add_argument('--fps',type=float,default=12);ap.add_argument('--columns',type=int,default=4);ap.add_argument('--padding',type=int,default=2);a=ap.parse_args()
    try:
        if a.mode=='compare':
            if len(a.frames)!=2:raise ValueError('compare requires exactly two images')
            result=compare(*a.frames)
        else:
            if not a.out:raise ValueError('--out required for atlas and preview')
            result=atlas(a.frames,a.out,a.columns,a.padding,a.fps) if a.mode=='atlas' else preview(a.frames,a.out,a.fps)
        print(json.dumps(result,indent=2));return 0
    except (ValueError,OSError) as e:print(json.dumps({'status':'blocked','reason':str(e)}));return 2
if __name__=='__main__':sys.exit(main())
