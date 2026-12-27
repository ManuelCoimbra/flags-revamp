#!/usr/bin/env python3
"""Trace the official pictures of the UK Flag Registry, which are free to reuse, into regions/.

python3 trace_flags.py PICTURES [GB-KEN ...]: PICTURES is a folder with GB-KEN.png and so on, from the pages that regions.json names.
The shapes have flat colours and lie on top of each other, so that no gaps show. Needs numpy, scipy, Pillow and potracer.
"""
import pathlib,sys,numpy as np,potrace
from PIL import Image
from scipy import ndimage as nd
from concurrent.futures import ProcessPoolExecutor
# colours from the field up; the colour of lines last
P={'GB-BKM':'d5000f 111111 ffffff fff0b0 ffd100 e8722a','GB-HAM':'dc241f ffd100 ffffff 007a33 a8a8a8 e8a020 6a2a14','GB-HEF':'9e1b32 ffffff 0a50a1','GB-HRT':'ffffff 0066d6 ffd100 964b00 5a0c0c 111111','GB-KEN':'d6000a ffffff 111111','GB-LAN':'ffd014 d6000a 8b0000 1fa347 3f7d00 111111','GB-LEC':'e8302a ffffff 0a0a0a','GB-NTT':'1b460b ffffff d5000f','GB-OXF':'00204c ffffff d2122e ffe41e','GB-SFK':'0066c8 ffd100 b98400 1a1a1a','GB-SHR':'ffef12 000e9c 111111','GB-SOM':'ffdf1b d6000f 0a6ad6 111111','GB-STS':'ffd100 d5000f','GB-WAR':'dc241f ffffff 111111','GB-XBE':'ffd100 007a33 74381b a02c20 a9743a c8501a 2a1a1a','GB-XCH':'0039b0 ffdf1b 4c5a6a a58c10','GB-XWE':'ffffff d5000f ffd014','GB-WIL':'ffffff 06843c e98000','GB-DUR':'003399 ffdf14'}
def paths(m,k,small):
    out=[];g=lambda p:f'{p.x/k:.1f} {p.y/k:.1f}'
    for c in potrace.Bitmap(~m).trace(turdsize=small,opttolerance=.5,alphamax=1.0):
        out.append('M'+g(c.start_point)+''.join(f'L{g(s.c)}L{g(s.end_point)}' if s.is_corner else f'C{g(s.c1)} {g(s.c2)} {g(s.end_point)}' for s in c.segments)+'z')
    return ''.join(out)
def one(c):
    im=Image.open(f'{sys.argv[1]}/{c}.png').convert('RGBA');im=Image.alpha_composite(Image.new('RGBA',im.size,'white'),im).convert('RGB')
    if c=='GB-HRT' or c=='GB-DUR':im=im.crop((2,2,im.width-2,im.height-2))
    W,H=im.size;k=(2 if c=='GB-XBE' else 3) if W<1500 else 1;im=im.resize((W*k,H*k),Image.LANCZOS)
    a=np.asarray(im).astype(np.int32);C=[tuple(int(h[i:i+2],16) for i in(0,2,4)) for h in P[c].split()]
    D=np.stack([((a-np.array(q))**2).sum(2) for q in C]);n=D.argmin(0);d=D.min(0)
    # what is no colour of the flag is the soft edge between two: it goes to the nearer of the sure colours around it
    sure=d<1700
    i=nd.distance_transform_edt(~sure,return_distances=False,return_indices=True);near=n[i[0],i[1]]
    line=len(C)-1 if sum(C[-1])<140 or c in('GB-HAM','GB-XCH') else None
    n=np.where(sure,n,near)
    if c=='GB-XCH':n[(D[1]>1500)&(D[3]<D[0])&(D[3]<D[2])]=line
    elif line is not None:n[D[line]<np.partition(D,1,0)[0]+1]=line  # thin dark lines are never quite dark
    # a rim of a third colour along an edge of two is no part of the picture
    for q in range(len(C)):
        if q==line:continue
        m=n==q;core=nd.binary_dilation(nd.binary_erosion(m,iterations=k),iterations=2*k)&m;bad=m&~core
        big=nd.binary_erosion(m,iterations=max(1,k-1));
        if bad.any():
            lab,_=nd.label(m);keep=np.isin(lab,np.unique(lab[big])) if big.any() else m;bad=m&~keep
            if bad.any():
                j=nd.distance_transform_edt(bad,return_distances=False,return_indices=True);n=n[j[0],j[1]]
    o=f'<path fill="#%02x%02x%02x" d="M0 0H{W}V{H}H0z"/>'%C[0]
    for q in range(1,len(C)):o+=f'<path fill="#%02x%02x%02x" d="{paths(n>=q,k,4*k*k)}"/>'%C[q] if q==1 else f'<path fill="#%02x%02x%02x" d="{paths(n==q,k,4*k*k)}"/>'%C[q]
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{o}</svg>\n';(pathlib.Path(__file__).parent/f'regions/{c}.svg').write_text(s);return c,len(s)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e:print(*e.map(one,sys.argv[2:] or P))
