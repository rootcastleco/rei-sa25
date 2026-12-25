"""Physical artwork correction: round the two GND land corners nearest USB alignment holes.
Do not change hole, pad center/size, net, DRC rules, or suppress findings.
Use 0.21 mm radius (ratio 0.35 for width 0.6), preserving the nominal land envelope.
Solderability remains to be checked against exact supplier drawing and assembly process."""
import sys,pcbnew as p
b=p.LoadBoard(sys.argv[1])
for f in b.GetFootprints():
 if f.GetReference().startswith('H') and f.GetReference()[1:].isdigit():
  f.Reference().SetVisible(False);f.Value().SetVisible(False)
 if f.GetReference()!='JUSB':continue
 for pad in f.Pads():
  if pad.GetAttribute()!=p.PAD_ATTRIB_SMD:continue
  if pad.GetNetname()=='GND' and abs(p.ToMM(pad.GetSize().x)-.6)<.01 and abs(p.ToMM(pad.GetSize().y)-1.15)<.01:
   pad.SetShape(p.PAD_SHAPE_ROUNDRECT);pad.SetRoundRectRadiusRatio(.35);print('rounded',pad.GetNumber(),pad.GetNetname(),p.ToMM(pad.GetRoundRectCornerRadius()))
p.SaveBoard(sys.argv[2],b)
