import pcbnew as p,json,collections,sys,os
src,base,out,routes=sys.argv[1:5]
ref=sys.argv[5] if len(sys.argv)>5 else 'logs/a0-circuit-for-routing.json'
B=p.LoadBoard(base)
ok=p.ImportSpecctraSES(B,src);print('import',ok,flush=True);assert ok
N={q['name']:q['source_net_id'] for q in json.load(open(ref)) if q['type']=='source_net'}
layers={p.F_Cu:'top',p.In2_Cu:'inner2',p.In3_Cu:'inner3',p.B_Cu:'bottom',p.In1_Cu:'inner1',p.In4_Cu:'inner4'}
def x(v):return p.ToMM(v.x)-100
def y(v):return 60-p.ToMM(v.y)
T=[];counts=collections.Counter()
for i,t in enumerate(B.GetTracks()):
 n=t.GetNetname()
 if n not in N:raise ValueError('unexpected net '+n)
 if isinstance(t,p.PCB_VIA):
  q=t.GetPosition();x0,y0=x(q),y(q);w=.15
  route=[dict(route_type='wire',x=x0,y=y0,layer='top',width=w),dict(route_type='via',x=x0,y=y0,from_layer='top',to_layer='bottom',via_diameter=p.ToMM(t.GetWidth()),via_hole_diameter=p.ToMM(t.GetDrillValue())),dict(route_type='wire',x=x0,y=y0,layer='bottom',width=w)]
  counts['vias']+=1
 else:
  a,b=t.GetStart(),t.GetEnd();layer=layers[t.GetLayer()];w=p.ToMM(t.GetWidth())
  route=[dict(route_type='wire',x=x(a),y=y(a),layer=layer,width=w),dict(route_type='wire',x=x(b),y=y(b),layer=layer,width=w)]
  counts[layer]+=1
 T.append(dict(type='pcb_trace',pcb_trace_id='fr_b3_'+str(i),connection_name=N[n],route=route))
print('physical geometry',counts,flush=True)
json.dump(T,open(routes,'w'),separators=(',',':'))
# Add two independent ground planes, not signal layers.
ground=B.FindNet('GND')
v=lambda x,y:p.VECTOR2I(p.FromMM(x+100),p.FromMM(60-y))
for layer in (p.In1_Cu,p.In4_Cu):
 z=p.ZONE(B);z.SetLayer(layer);z.SetNet(ground);z.SetLocalClearance(p.FromMM(.13));z.SetMinThickness(p.FromMM(.15));z.SetThermalReliefGap(p.FromMM(.2));z.SetThermalReliefSpokeWidth(p.FromMM(.25));o=z.Outline();o.NewOutline()
 for xy in [(-91.5,-51.5),(91.5,-51.5),(91.5,51.5),(-91.5,51.5)]:o.Append(v(*xy))
 B.Add(z)
B.BuildConnectivity()
p.ZONE_FILLER(B).Fill(B.Zones())
p.SaveBoard(out,B)
print('Saved board with',len(B.GetTracks()),'tracks/vias and',len(B.Zones()),'GND planes',flush=True)
