# Independent DRC, Routing & Verification Audit

> **Designed by [Batuhan Ayribas](https://batuhanayribas.com) at [Rootcastle Engineering & Innovation](https://rootcastle.com)**

Open-source hardware earns trust through **radical engineering transparency**. Rather than hiding open routing items or suppressing DRC warnings, every revision of REI-SA25 is published alongside its exact, unmodified **KiCad 10 independent DRC JSON reports** (`evidence/kicad-drc-*.json`).

---

## 1. Revision Comparison Matrix

| Metric | Rev B2 (`REI-SA25_B2_populated`) | Rev B5R (`REI-SA25_B5_placement-fixed`) |
|---|---|---|
| **Role in Repository** | Routed 6-layer engineering snapshot | DRC-clean placement baseline for final routing |
| **Placed Components** | `288 / 288` (+ 4× M3 mounting holes = 292 footprints) | `288 / 288` (+ 4× M3 mounting holes = 292 footprints) |
| **3D Envelope Models Assigned** | `288 / 288` (40 reusable parametric STEP files) | `288 / 288` (40 reusable parametric STEP files) |
| **Copper Segments** | `3,343` (`F.Cu`: 2,970 · `In2.Cu`: 234 · `In3.Cu`: 101 · `B.Cu`: 38) | `0` (intentionally unrouted blank) |
| **Through-Hole Vias** | `552` (`0.40 mm` pad / `0.20 mm` drill) | `0` |
| **Internal Solid GND Zones** | `2` (`In1.Cu`, `In4.Cu`) | Defined in `instrument.circuit.tsx` |
| **ADC Source Terminations** | Distant grouped block | **27 parts radially relocated** next to `UADC` pins |
| **USB-C GND Pad Geometry** | Rectangular (`0.60 × 1.15 mm`) | **Rounded corners (`R = 0.21 mm`)** — clears NPTH |
| **KiCad 10 Independent DRC Violations** | **`35`** (`29` clearance, `4` hole clearance, `2` hole-to-hole) | **`0`** placement / copper / hole / silk violations |
| **Unconnected Items (Opens)** | **`71`** | `499` (expected — unrouted placement blank) |
| **Fabrication Approved?** | **NO — Engineering Snapshot Only** | **NO — Awaiting Final Routing & Bench Verification** |

---

## 2. Detailed Breakdown of Rev B2 DRC Findings (`evidence/kicad-drc-b2-populated.json`)

| Violation Category | Count | Measured Worst Case vs. Rule | Root Cause & Remediation Path |
|---|---|---|---|
| `clearance` | 29 | `0.1139 mm` – `0.1280 mm` vs. `0.1300 mm` rule | Tight autorouter trace nudges near fine-pitch QFN/TQFP fanouts; resolved by clean B5R re-routing with `0.13 mm` strict DRC |
| `hole_clearance` | 4 | `0.1750 mm` – `0.1900 mm` vs. `0.2000 mm` rule | 2× at `JUSB` GND land corners (**already fixed in B5R** via `0.21 mm` corner rounding) + 2× nearby via-to-hole clearances |
| `hole_to_hole` | 2 | `< 0.1000 mm` rule | Tight via proximity near pin-header/connector drill array; eliminated in B5R fresh routing |
| `unconnected_items` | 71 | Power rails (`P3V3`: 5, `D1V8`: 3, `ADC_1V8`: 2, `P2V5`: 2, `GND`: 1) + partial FT232H FIFO & peripheral branches | Routing pass was halted prior to B5R ADC placement rework |

---

## 3. Copper & Via Distribution (Rev B2 Snapshot)

| Layer | Function | Routed Segments | Copper Area / Pour |
|---|---|---|---|
| `F.Cu` (L1) | Component placement & primary signal routing | `2,970` (88.8%) | `1,772.26 mm²` |
| `In1.Cu` (L2) | Solid unbroken GND reference plane | Plane Pour | Full board minus `0.5 mm` edge margin |
| `In2.Cu` (L3) | Internal signal escape layer 1 | `234` (7.0%) | Routed traces |
| `In3.Cu` (L4) | Internal signal escape layer 2 | `101` (3.0%) | Routed traces |
| `In4.Cu` (L5) | Solid unbroken GND reference plane | Plane Pour | Full board minus `0.5 mm` edge margin |
| `B.Cu` (L6) | Secondary routing & bottom silkscreen | `38` (1.1%) | `298.23 mm²` |

---

## 4. Path to Production (`v1.0` Release Checklist)

Before sending Gerbers to fabrication or energizing a physical board, the following gates must all reach **PASS**:

- [x] **Architecture & BOM Selection**: 288 components across 8 subsystems fully specified with MPNs
- [x] **Hardware-as-Code Source**: Complete `tscircuit` source (`placement-source/instrument.circuit.tsx`) & netlist database (`design.json`)
- [x] **3D Mechanical Envelope Verification**: 288/288 components assigned parametric STEP models; zero mechanical overlaps in B5R
- [x] **B5R Placement DRC Gate**: `0` placement, copper, hole-clearance, and silkscreen violations in KiCad 10
- [ ] **Final B5R 6-Layer Routing & 0-DRC Sign-Off**: `0` violations and `0` unconnected items in KiCad 10 DRC with unbroken `In1.Cu`/`In4.Cu` GND planes and verified `90 Ω` USB / `100 Ω` CLK length matching
- [ ] **OEM 3D CAD & Enclosure Fit Check**: Replace parametric envelope models with OEM manufacturer STEP models for exact mating heights (BNCs, Banana jacks, IDC, USB-C)
- [ ] **DMM Fuse & Safety Verification**: Confirm exact interrupt rating and footprint for `F1` (`0466.125NRHF`) and verify low-voltage bench compliance
- [ ] **USB-C Supervisor Firmware & Bench Gate**: Compile, flash, and bench-validate `ATtiny1604` + `TUSB320` fail-closed power state machine (or upgrade CC controller for uninterrupted dynamic current detection)
- [ ] **ECP5-25F Gateware & Host Software**: Finalize open-source Yosys/nextpnr capture ring + trigger RTL and USB-C streaming host interface

---

*Rootcastle Engineering & Innovation — [rootcastle.com](https://rootcastle.com) | [batuhanayribas.com](https://batuhanayribas.com)*
