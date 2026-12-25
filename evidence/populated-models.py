"""Generate dimensioned STEP body envelopes for ALL placed components.
Not OEM models; derived from footprint/pad dimensions and nominal package names.
Existing connector envelope STEP is reused. Per-reference manifest supports KiCad assignment."""
import cadquery as cq,json,pathlib,re,math,hashlib,shutil,collections
from cadquery import importers
D=json.load(open('src/design-b5.json'));F=D['footprints'];P=D['components'];dest=pathlib.Path('review/component-models');dest.mkdir(exist_ok=True)
def box(w,h,z,c=(0,0,0)):
 return cq.Workplane('XY').box(w,h,z).translate(c)
def cyl(r,h,c=(0,0,0)):
 return cq.Workplane('XY').circle(r).extrude(h).translate(c)
def add(A,s,n,col):A.add(s,name=n,color=cq.Color(*col))
SILVER=(.73,.75,.77);BLACK=(.07,.08,.09);TAN=(.66,.49,.3);WHITE=(.89,.87,.8);COPPER=(.54,.36,.17);GREEN=(.23,.65,.3)
dims={'0402':(1,.5,.38),'0603':(1.6,.8,.55),'0805':(2,1.25,.85),'1206':(3.2,1.6,1.1),'2512':(6.35,3.2,.8),
'TI-RGC0064H':(9,9,.95),'TI-RGT0016':(3,3,.9),'AK3B-3225':(3.2,2.5,1.05),
'Package_TO_SOT_SMD:SOT-23':(2.9,1.3,1.1),'Package_TO_SOT_SMD:SOT-23-5':(2.9,1.6,1.1),'Package_TO_SOT_SMD:SOT-23-6':(2.9,1.6,1.1),
'Diode_SMD:D_SOD-323':(1.7,1.25,.95),'Diode_SMD:D_SOD-882':(1,.6,.45),
'Relay_SMD:Relay_DPDT_Omron_G6K-2F-Y':(10,6.5,5.2),'Inductor_SMD:L_Coilcraft_XAL4020-XXX':(4,4,2.1),'LED_SMD:LED_0603_1608Metric':(1.6,.8,.65)}
connector={'bnc':'BNC_031-5431_revL_envelope.step','banana':'Cliff_FCR7350_S16N-PC_envelope.step','usb':'GCT_USB4105_envelope.step','idc':'Wurth_WR-BHD_61201621721_envelope.step'}
def nominal(foot,pads):
 if foot in dims:return dims[foot]
 m=re.search(r'(\d+(?:\.\d+)?)x(\d+(?:\.\d+)?)mm',foot)
 if m:
  w,h=float(m.group(1)),float(m.group(2)); z=1.5 if ('QFP' in foot or 'SOIC' in foot) else 1.05 if 'TSSOP' in foot else .9
  return w,h,z
 xs=[q['x'] for q in pads];ys=[q['y'] for q in pads]
 return max(1,max(xs)-min(xs)+1),max(1,max(ys)-min(ys)+1),1.1
manifest={};cache={}
for p in P:
 foot=p['foot']; name=p['name'];variant=p['kind'] if foot in {'0402','0603','0805','1206','2512'} else 'package'
 if p['model']:
  key=p['model']+(':'+name if p['model']=='banana' else '')
  fname='connector_'+key.replace(':','_')+'.step'
  if key not in cache:
   A=cq.Assembly();s=importers.importStep(str(pathlib.Path('models')/connector[p['model']]))
   col={'bnc':SILVER,'usb':SILVER,'idc':BLACK,'banana':( .71,.06,.06) if name=='JV' else (.86,.63,.05) if name=='JMA' else BLACK}[p['model']]
   add(A,s,'envelope',col);A.save(str(dest/fname));cache[key]=fname
  rot=0 # existing connector envelope axes align with board front/rear
 else:
  key=foot+'|'+variant;fname='part_'+re.sub('[^A-Za-z0-9_-]+','_',foot)[:75]+'_'+variant+'_'+hashlib.sha1(key.encode()).hexdigest()[:5]+'.step'
  if key not in cache:
   pads=F[foot];A=cq.Assembly()
   w,h,z=nominal(foot,pads)
   if foot in {'0402','0603','0805','1206','2512'}:
    color=BLACK if variant in ('R','L') else TAN
    end=w*.19
    add(A,box(w-2*end,h,z,(0,0,z/2+.05)),'body',color)
    for j,x in enumerate([-(w-end)/2,(w-end)/2]):add(A,box(end,h+.025,z+.03,(x,0,z/2+.05)),'end'+str(j),SILVER)
   elif 'PinHeader' in foot:
    xs=[q['x'] for q in pads];ys=[q['y'] for q in pads];cx=(min(xs)+max(xs))/2;cy=(min(ys)+max(ys))/2
    add(A,box(max(xs)-min(xs)+2.5,max(ys)-min(ys)+2.5,2.4,(cx,cy,1.2)),'housing',BLACK)
    for j,q in enumerate(pads):add(A,box(.64,.64,8,(q['x'],q['y'],1.9)),'pin'+str(j),(.72,.56,.19))
   elif 'Relay' in foot:
    add(A,box(w,h,z,(0,0,z/2+.1)),'housing',(.17,.20,.26))
    for j,q in enumerate(pads):
     if q['pin']:add(A,box(q['w']*.9,q['h']*.9,.22,(q['x'],q['y'],.1)),'terminal'+str(j),SILVER)
   elif 'Inductor' in foot:
    add(A,box(w,h,z,(0,0,z/2+.1)),'ferrite',(.18,.18,.18))
    for j,q in enumerate(pads):
     if q['pin']:add(A,box(q['w']*.9,q['h']*.9,.22,(q['x'],q['y'],.1)),'terminal'+str(j),SILVER)
   elif 'LED_' in foot:
    add(A,box(w,h,.24,(0,0,.12)),'substrate',WHITE)
    add(A,box(w*.65,h*.8,z-.24,(0,0,(z-.24)/2+.24)),'lens',GREEN)
    for j,q in enumerate(pads):
     if q['pin']:add(A,box(.36,.55,.1,(q['x'],q['y'],.05)),'terminal'+str(j),SILVER)
   elif 'Crystal' in foot or 'AK3B' in foot:
    add(A,box(w,h,z*.45,(0,0,z*.45/2+.03)),'ceramic',WHITE);add(A,box(w*.95,h*.95,z*.55,(0,0,z*.45+z*.55/2+.03)),'metal',SILVER)
   else:
    add(A,box(w,h,z,(0,0,z/2+.12)),'body',BLACK)
    for j,q in enumerate(pads):
     if not q['pin'] or q.get('type') not in ('smd','thru_hole'):continue
     px,py=q['x'],q['y'];pw,ph=q['w']*.83,q['h']*.83
     if max(abs(px)/(w/2),abs(py)/(h/2))>0.94:
      add(A,box(max(.08,pw),max(.08,ph),.15,(px,py,.075)),'lead'+str(j),SILVER)
    # package pin-one identification dot (orientation guide, not exact OEM marking)
    if 'QFP' in foot or 'QFN' in foot or 'TI-RG' in foot or 'SOIC' in foot or 'TSSOP' in foot:
     add(A,cyl(min(w,h)*.035,.015,(-w*.38,h*.38,z+.12)),'pin1',(.51,.52,.53))
   A.save(str(dest/fname));cache[key]=fname
  rot=p['rotation']
 manifest[name]={'file':fname,'rotation':rot,'footprint':foot,'mpn':p['mpn']}
json.dump(manifest,open('review/populated-model-manifest.json','w'),indent=2)
print('models',len(cache),'assigned',len(manifest))
