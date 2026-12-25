import json,sys,os,csv,collections,math,pcbnew as p
base=sys.argv[1];out=sys.argv[2];design=sys.argv[3]
D=json.load(open(design));P={q['name']:q for q in D['components']};M=json.load(open('review/populated-model-manifest.json'))
B=p.LoadBoard(base);count=0
for f in B.GetFootprints():
 name=f.GetReference()
 if name not in P:
  # Mounting holes are not installed electrical components; remove their intrusive reference text.
  if name.startswith('H'):f.Reference().SetVisible(False);f.Value().SetVisible(False)
  continue
 q=P[name];m=M[name]
 # Board importer baked original pad transforms into each footprint. B5 moved footprints have
 # native orientation; subtract that from desired body orientation, so actual model aligns.
 desired=0 if q.get('model') else q['rotation']
 relative=desired-f.GetOrientationDegrees()
 fx=p.ToMM(f.GetPosition().x)-100; fy=60-p.ToMM(f.GetPosition().y)
 dx=q["x"]-fx;dy=q["y"]-fy
 ang=math.radians(-f.GetOrientationDegrees());ox=dx*math.cos(ang)-dy*math.sin(ang);oy=dx*math.sin(ang)+dy*math.cos(ang)
 model=p.FP_3DMODEL();model.m_Filename='${KIPRJMOD}/component-models/'+m['file'];model.m_Scale=p.VECTOR3D(1,1,1);model.m_Offset=p.VECTOR3D(ox,oy,0);model.m_Rotation=p.VECTOR3D(0,0,relative)
 f.Add3DModel(model);count+=1
print('3D populated',count,'of',len(P))
assert count==len(P)
B.BuildConnectivity();p.SaveBoard(out,B)
# Preserve reference coordinates and net topology in a native editable assembly list.
with open(out.replace('.kicad_pcb','-placements.csv'),'w') as h:
 w=csv.writer(h);w.writerow(['Reference','MPN','Footprint','X_mm_centered','Y_mm_up_centered','Rotation_CCW_deg','Side','Section','Model_accuracy'])
 for q in P.values():w.writerow([q['name'],q['mpn'],q['foot'],q['x'],q['y'],q['rotation'],'Top',q['section'],'Parametric package envelope'])
