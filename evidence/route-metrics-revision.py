import json,math,collections,heapq,sys,csv
R=json.load(open(sys.argv[1]));C=json.load(open(sys.argv[3]));S=json.load(open(sys.argv[4]))
names={q['source_net_id']:q['name'] for q in C if q['type']=='source_net'}
pts={c['name']:c['pointsToConnect'] for c in S['connections'] if c['name'].startswith('source_net_')}
netdata=collections.defaultdict(list)
for t in R:netdata[t['connection_name']].append(t)
layers=collections.Counter();total=0;vias=set()
graphs={}
for k,ts in netdata.items():
 g=collections.defaultdict(list);length=0
 def v(a):return (round(a['x'],5),round(a['y'],5),a['layer'])
 def edge(a,b,w):g[a].append((b,w));g[b].append((a,w))
 for t in ts:
  for a,b in zip(t['route'],t['route'][1:]):
   if a['route_type']==b['route_type']=='wire' and a['layer']==b['layer']:
    l=math.hypot(a['x']-b['x'],a['y']-b['y']);length+=l;layers[a['layer']]+=1;edge(v(a),v(b),l)
  for a in t['route']:
   if a['route_type']=='via':
    x,y=round(a['x'],5),round(a['y'],5);vias.add((k,x,y))
    for l in ('top','inner1','inner2','inner3','inner4','bottom'):
     if l!='top':edge((x,y,'top'),(x,y,l),0)
 graphs[k]=(g,length);total+=length
# Length sums quantify copper, not propagation delay. Distinct connected path metrics
# are only reported when the recorded route graph actually reaches both pad centers.
def path(name,a,b):
 k=next(k for k,n in names.items() if n==name);g,ln=graphs.get(k,({},0))
 p,q=(next(p for p in pts[k] if p['port_selector']==x) for x in (a,b))
 def near(p):
  vs=[z for z in g if z[2]==p['layer']]
  if not vs:return None
  z=min(vs,key=lambda z:math.hypot(z[0]-p['x'],z[1]-p['y']))
  return z if math.hypot(z[0]-p['x'],z[1]-p['y'])<=.3 else None
 u,w=near(p),near(q)
 if u is None or w is None:return None
 d={u:0};h=[(0,u)]
 while h:
  cost,x=heapq.heappop(h)
  if x==w:return round(cost,3)
  if cost!=d.get(x):continue
  for y,l in g[x]:
   nc=cost+l
   if nc<d.get(y,1e20):d[y]=nc;heapq.heappush(h,(nc,y))
 return None
spec=[('USB_DP','JUSB.A6_A6','UUSB.7_DP'),('USB_DM','JUSB.A7_A7','UUSB.6_DM'),('CLK_P','C25.pin2','UADC.25_CLKP'),('CLK_N','C26.pin2','UADC.26_CLKM')]
paths={n:path(n,a,b) for n,a,b in spec}
out={'physical_paths':len(R),'routed_nets_with_any_copper':len(netdata),'wire_segments_by_layer':dict(layers),'unique_vias':len(vias),'planar_copper_length_mm':round(total,1),'critical_path_lengths_mm_graph_estimates':paths,'critical_length_difference_mm':{'USB':abs(paths['USB_DP']-paths['USB_DM']) if None not in (paths['USB_DP'],paths['USB_DM']) else None,'CLK':abs(paths['CLK_P']-paths['CLK_N']) if None not in (paths['CLK_P'],paths['CLK_N']) else None}}
json.dump(out,open(sys.argv[2],'w'),indent=2);print(json.dumps(out,indent=2))
with open(sys.argv[2].replace('.json','-nets.csv'),'w') as f:
 w=csv.writer(f);w.writerow(['Net','Copper paths','Total planar length mm','Vias'])
 for k in names:w.writerow([names[k],len(netdata[k]),round(graphs.get(k,({},0))[1],3),sum(v[0]==k for v in vias)])
