## Summary
Describe the hardware, firmware, RTL, or documentation changes in this PR.

## Affected Areas
- [ ] `placement-source/` (tscircuit Hardware-as-Code)
- [ ] `pcb/` (KiCad 10 PCB & 3D STEP models)
- [ ] `manufacturing/` (Gerbers, Drill, BOM, CPL, Plots)
- [ ] `docs/` / `evidence/` (Analyses & verification artifacts)

## Engineering Verification Checklist
- [ ] Independent KiCad 10 DRC run attached (if PCB modified; zero relaxed rules)
- [ ] Electrical safety & common-USB-GND constraints preserved
- [ ] BOM / CPL / STEP exports regenerated if placements changed
