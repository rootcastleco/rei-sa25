"""Alternate B5 placement: radial ADC source terminations, using real pad extents.
Keeps all net identities/part values, connector locations unchanged.
Outputs placement-only candidate; routing and DRC must establish suitability."""
import json,math,random,copy,csv
D=json.load(open('src/design.json'));P=D['components'];F=D['footprints'];U=next(p for p in P if p['name']=='UADC')
move={p['name'] for p in P if p['name'] in {f'R{i}' for i in range(23,49)}|{'C23'}}
def trans(x,y,rot):
 t=math.radians(rot);return x*math.cos(t)-y*math.sin(t),x*math.sin(t)+y*math.cos(t)
def box(p):
 # Footprint bounding rectangle including pads and 0.20 assembly allowance
 ext=[]
 for q in F[p['foot']]:
  x,y=trans(q['x'],q['y'],p['rotation']); w=q['w'];h=q['h']
  angle=math.radians(p['rotation']+q.get('angle',0))
  ew=(abs(math.cos(angle))*w+abs(math.sin(angle))*h)/2
  eh=(abs(math.sin(angle))*w+abs(math.cos(angle))*h)/2
  ext.append((p['x']+x-ew,p['y']+y-eh,p['x']+x+ew,p['y']+y+eh))
 if not ext:return (p['x']-.5,p['y']-.5,p['x']+.5,p['y']+.5)
 return (min(q[0] for q in ext)-.18,min(q[1] for q in ext)-.18,max(q[2] for q in ext)+.18,max(q[3] for q in ext)+.18)
def clash(a,b):
 return a[0]<b[2] and a[2]>b[0] and a[1]<b[3] and a[3]>b[1]
fixed=[box(p) for p in P if p['name'] not in move]
pins={U['nets'].get(q['pin']):q for q in F[U['foot']] if q['pin'] in U['nets']}
# R48 and C23 move closer to bottom edge clock/VCM pins; source-only resistor on other side.
special={'R48':(-50.5,-25.1,0),'C23':(-51.6,-27.1,0)}
cand={}
for p in P:
 if p['name'] not in move:continue
 name=p['name'];n=p['nets'].get('1')
 if name in special:
  ox,oy,rot=special[name];xy=[]
  for dx in [0,.4,-.4,.8,-.8,1.2,-1.2,1.6,-1.6,2,-2]:
   for dy in [0,-.5,.5,-1,1,-1.5,1.5,-2,2]:
    xy.append((ox+dx,oy+dy,rot,math.hypot(dx,dy)*2))
 else:
  q=pins[n];px,py=U['x']+q['x'],U['y']+q['y'];side='x' if abs(q['x'])>abs(q['y']) else 'y'
  if side=='x':nx=1 if q['x']>0 else -1;ny=0
  else:nx=0;ny=1 if q['y']>0 else -1
  rot=round(math.degrees(math.atan2(ny,nx)))%360
  tx,ty=-ny,nx
  xy=[]
  for dist in [1.5,2.2,3.0,3.7,4.5,5.2,6,6.7,7.5,8.2,9,10,11,12]:
   for lat in [0,.12,-.12,.25,-.25,.5,-.5,.75,-.75,1,-1,1.5,-1.5,2,-2]:
    x,y=px+nx*dist+tx*lat,py+ny*dist+ty*lat
    xy.append((x,y,rot,dist+3*abs(lat)))
 a=[]
 for x,y,r,score in xy:
  c={**p,'x':round(x,3),'y':round(y,3),'rotation':r};b=box(c)
  if not any(clash(b,f) for f in fixed):a.append((score,b,c))
 a.sort(key=lambda v:v[0]);cand[name]=a
print('candidate counts',[(k,len(v)) for k,v in cand.items()])
best=None
for seed in range(350):
 rng=random.Random(seed)
 order=sorted(cand,key=lambda k:len(cand[k])*(.5+rng.random())) if seed else sorted(cand,key=lambda k:len(cand[k]))
 chosen={};used=[];cost=0
 for name in order:
  available=[v for v in cand[name] if not any(clash(v[1],u) for u in used)]
  if not available:break
  # selection bias toward near source, with limited random exploration
  idx=0 if seed%4==0 else min(len(available)-1,int(rng.random()**3*min(8,len(available))))
  s,b,c=available[idx];used.append(b);chosen[name]=c;cost+=s
 key=(len(chosen),-cost)
 if best is None or key>best[0]:best=(key,chosen)
 if len(chosen)==len(cand) and seed%100==0:print('seed',seed,'cost',cost,flush=True)
print('best',best[0])
assert len(best[1])==len(cand), 'could not fit all terminations'
N=copy.deepcopy(D);N['components']=[best[1].get(p['name'],p) for p in P]
json.dump(N,open('src/design-b5.json','w'),indent=2)
with open('review/B5-placement-changes.csv','w') as f:
 w=csv.writer(f);w.writerow(['ref','old_x','old_y','old_rotation','new_x','new_y','new_rotation'])
 for p in P:
  if p['name'] in best[1]:
   c=best[1][p['name']];w.writerow([p['name'],p['x'],p['y'],p['rotation'],c['x'],c['y'],c['rotation']])
print('saved')
