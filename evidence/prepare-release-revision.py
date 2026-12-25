import json,math,sys,collections
J=json.load(open(sys.argv[3]));S=json.load(open(sys.argv[4]));T=json.load(open(sys.argv[1]));out=sys.argv[2] if len(sys.argv)>2 else 'src/routed-release.json'
nets={x['source_net_id']:x['name'] for x in J if x['type']=='source_net'}
trace_ids={}
for x in J:
 if x['type']=='source_trace':
  for nid in x['connected_source_net_ids']:trace_ids.setdefault(nid,x['source_trace_id'])
ports={c['name']:c['pointsToConnect'] for c in S['connections'] if c['name'].startswith('source_net_')}
def dist(a,b):return math.hypot(a['x']-b['x'],a['y']-b['y'])
for t in T:
 t.pop('bbox',None)
 root=t['connection_name'];t['source_trace_id']=trace_ids[root]
 # Only snap actual endpoints within 0.11 mm of the original port.
 if not t['route']:continue
 for i,key in [(0,'start_pcb_port_id'),(-1,'end_pcb_port_id')]:
  q=t['route'][i]
  if q['route_type']!='wire':continue
  pp=min(ports[root],key=lambda p:dist(q,p))
  if dist(q,pp)<=.11 and q['layer']==pp['layer']:
   new={**q,'x':pp['x'],'y':pp['y'],key:pp['pcb_port_id']}
   if i==0:t['route'].insert(0,new)
   else:t['route'].append(new)
json.dump(T,open(out,'w'),separators=(',',':'))
print(len(T),'physical traces prepared; explicit source ID from same electrical net')
