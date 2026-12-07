"""Report diagram edges that pass close to a node they do not connect. Usage: python build/passcheck.py"""
import sys,math,io,contextlib,os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()):
    import build
from common import PATTERNS
def segd(px,py,ax,ay,bx,by):
    dx,dy=bx-ax,by-ay; L=dx*dx+dy*dy
    t=max(0,min(1,((px-ax)*dx+(py-ay)*dy)/L))
    return math.hypot(px-(ax+t*dx),py-(ay+t*dy)), t
for p in PATTERNS:
    d=p['diagram']; N={n['id']:n for n in d['nodes']}
    for e in d['edges']:
        a,b=N[e['from']],N[e['to']]
        for n in d['nodes']:
            if n['id'] in (a['id'],b['id']): continue
            dist,t=segd(n['x'],n['y'],a['x'],a['y'],b['x'],b['y'])
            if dist<7 and 0<t<1: print(p['id'], e['from'],'->',e['to'],'passes',n['id'],round(dist,1))
