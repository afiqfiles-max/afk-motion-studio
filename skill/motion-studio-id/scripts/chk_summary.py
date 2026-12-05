#!/usr/bin/env python3
"""chk_summary.py [from to] — run in a HyperFrames project after `npx hyperframes check --json`.
Summarises the newest .hyperframes/artifacts/checks/*.json: one line per (severity, code, selector), optional time window."""
import json,sys,glob,os,collections
f=sorted(glob.glob('.hyperframes/artifacts/checks/*.json'),key=os.path.getmtime)[-1]
d=json.load(open(f))
lo,hi=(float(sys.argv[1]),float(sys.argv[2])) if len(sys.argv)>2 else (-1,1e9)
def walk(o,path=''):
    if isinstance(o,dict):
        if 'code' in o and 'severity' in o: yield path,o
        for k,v in o.items(): yield from walk(v,path+'/'+k)
    elif isinstance(o,list):
        for v in o: yield from walk(v,path)
seen=collections.Counter()
for p,x in walk(d):
    t=x.get('time')
    if t is not None and not (lo<=t<=hi): continue
    key=(x['severity'],x['code'],x.get('selector'))
    seen[key]+=1
    if seen[key]==1: print(x['severity'][:4],x['code'],'|',x.get('selector'),'|',t,'|',x.get('message','')[:260])
print('totals',collections.Counter(k[0] for k in seen.elements()))
