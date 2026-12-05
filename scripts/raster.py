"""Small bounded PNG reader for QA: 8-bit noninterlaced RGB/RGBA only.

Unsupported formats are blocked explicitly; use an established image editor to
export an RGBA8 inspection copy. Source images are never modified.
"""
import struct
import zlib
from pathlib import Path

MAX_PIXELS=16_777_216

def chunk(kind,data):
    return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)

def save_png(path,w,h,pixels):
    if not 0<w*h<=MAX_PIXELS or len(pixels)!=w*h*4: raise ValueError('Invalid image buffer')
    raw=b''.join(b'\0'+bytes(pixels[y*w*4:(y+1)*w*4]) for y in range(h))
    data=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(raw))+chunk(b'IEND',b'')
    Path(path).write_bytes(data)

def load_png(path):
    if Path(path).stat().st_size>128*1024*1024: raise ValueError('PNG exceeds inspection size limit')
    data=Path(path).read_bytes()
    if data[:8]!=b'\x89PNG\r\n\x1a\n':raise ValueError('Invalid PNG signature')
    pos=8; compressed=bytearray(); header=None; ended=False
    while pos<len(data):
        if pos+12>len(data):raise ValueError('Truncated PNG chunk')
        size=struct.unpack('>I',data[pos:pos+4])[0];kind=data[pos+4:pos+8]
        payload=data[pos+8:pos+8+size]
        if pos+12+size>len(data):raise ValueError('Truncated PNG data')
        if zlib.crc32(kind+payload)&0xffffffff != struct.unpack('>I',data[pos+8+size:pos+12+size])[0]:raise ValueError('PNG CRC mismatch')
        if kind==b'IHDR':
            if header or len(payload)!=13:raise ValueError('Invalid PNG header')
            header=struct.unpack('>IIBBBBB',payload)
        elif kind==b'IDAT':compressed.extend(payload)
        elif kind==b'IEND':ended=True;break
        elif kind in (b'tRNS',b'acTL'):raise ValueError('Transparency-key or animated PNG unsupported; export RGBA8 inspection copy')
        pos+=12+size
    if not header or not ended:raise ValueError('Incomplete PNG')
    w,h,depth,mode,comp,filt,interlace=header
    if w<=0 or h<=0 or w*h>MAX_PIXELS:raise ValueError('PNG dimensions exceed inspection limit')
    if depth!=8 or mode not in (2,6) or comp or filt or interlace:raise ValueError('Only noninterlaced RGB8/RGBA8 supported')
    bpp=4 if mode==6 else 3;stride=w*bpp;expected=h*(stride+1)
    try:
        dec=zlib.decompressobj();raw=dec.decompress(compressed,expected+1)
    except zlib.error as e:raise ValueError('Invalid PNG compression') from e
    if len(raw)!=expected or not dec.eof or dec.unused_data:raise ValueError('PNG decompression length mismatch')
    out=bytearray();prev=bytearray(stride)
    for y in range(h):
        f=raw[y*(stride+1)];row=bytearray(raw[y*(stride+1)+1:(y+1)*(stride+1)])
        if f>4:raise ValueError('Unknown PNG filter')
        for i in range(stride):
            a=row[i-bpp] if i>=bpp else 0;b=prev[i];c=prev[i-bpp] if i>=bpp else 0
            if f==1: pred=a
            elif f==2: pred=b
            elif f==3: pred=(a+b)//2
            elif f==4:
                p=a+b-c;pa,pb,pc=abs(p-a),abs(p-b),abs(p-c)
                pred=a if pa<=pb and pa<=pc else b if pb<=pc else c
            else:pred=0
            row[i]=(row[i]+pred)&255
        if bpp==4:out.extend(row)
        else:
            for i in range(0,len(row),3):out.extend(row[i:i+3]);out.append(255)
        prev=row
    return w,h,out
