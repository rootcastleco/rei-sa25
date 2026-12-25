# Manufacturing & CAM Package Guide — Rootcastle REI-SA25

> ⚠️ **CRITICAL ENGINEERING RELEASE NOTICE — READ BEFORE FABRICATION**
>
> **Do NOT blindly submit these files for paid fabrication or energize a prototype without first closing the open release gates!**
> - **`rev-b2-routed-snapshot/`** contains a complete CAM preview package (Gerbers, Excellon Drills, IPC-D-356, BOM, CPL, PDFs) exported from the routed B2 board for **CAM inspection, quoting, and DFM review**. Per independent KiCad 10 DRC (`evidence/kicad-drc-b2-populated.json`), B2 currently has **35 DRC violations and 71 unconnected nets**.
> - **`rev-b5r-placement-baseline/`** is the **0-DRC-violation placement baseline** (`evidence/kicad-drc-b5-placement-fixed.json`) with radial ADC source terminations and rounded USB-C GND lands, ready for final 6-layer routing sign-off.
> - Hardware USB-C power supervisor verification (`docs/POWER_TREE_AND_USB_C.md`) remains an independent release gate.

---

## Package Contents

### 1. `rev-b2-routed-snapshot/` (Routed CAM Review Package)
| Directory / File | Contents | Intended Use |
|---|---|---|
| `REI-SA25_B2_gerbers_and_drill_PREVIEW_ONLY.zip` | Single-archive RS-274X/X2 Gerbers + Excellon Drills | Upload to JLCPCB / PCBWay / GerbView for DFM inspection & quoting |
| `gerbers/` | `F.Cu`, `In1.Cu`, `In2.Cu`, `In3.Cu`, `In4.Cu`, `B.Cu`, `F/B.Mask`, `F/B.SilkS`, `F/B.Paste`, `Edge.Cuts`, `.gbrjob` | Individual Gerber layers |
| `drill/` | `PTH.drl`, `NPTH.drl`, PDF Drill Map | Excellon CNC drill coordinates & tool chart |
| `bom/` | `*_bom_grouped.csv`, `*_bom_detailed.csv`, `*_bom_jlcpcb.csv` | Component procurement & SMT quoting (288 parts, 75 unique MPNs) |
| `cpl/` | `*_cpl_jlcpcb.csv` (bottom-left board origin), `*_kicad_pos.csv` | Pick-and-place centroid data |
| `ipc/` | `REI-SA25_B2.d356` | IPC-D-356 electrical bare-board test netlist |
| `plots/` | `REI-SA25_B2_fabrication_layers.pdf` | Multi-page copper, silkscreen & assembly drawing PDF |

### 2. `rev-b5r-placement-baseline/` (0-DRC Placement Baseline)
| Directory / File | Contents | Intended Use |
|---|---|---|
| `bom/` | `*_bom_grouped.csv`, `*_bom_detailed.csv`, `*_bom_jlcpcb.csv` | Updated Rev B5R BOM |
| `cpl/` | `*_cpl_jlcpcb.csv`, `*_kicad_pos.csv` | Updated centroid file reflecting 27 radially re-placed ADC components |
| `3d/` | `REI-SA25_B5R_populated.step` | Complete 3D STEP assembly with all 288 parametric envelope models |
| `plots/` | `REI-SA25_B5R_placement_top.pdf` | Top placement, silkscreen & courtyard verification plot |

---

## Recommended PCB Fabrication Parameters (Target Production Spec)

| Parameter | Target Specification |
|---|---|
| **Dimensions** | `184.0 mm × 104.0 mm` |
| **Layers** | `6 Layers` (`F.Cu` / `GND` / `In2` / `In3` / `GND` / `B.Cu`) |
| **Stackup** | `1.6 mm` FR-4 TG155+ (e.g., JLCPCB `JLC06161H-3313` controlled impedance) |
| **Copper Weight** | `1 oz` outer, `0.5 oz` or `1 oz` inner |
| **Controlled Impedance** | `90 Ω ± 10%` diff (`USB_HS`), `100 Ω ± 10%` diff (`SAMPLE_XO`) |
| **Surface Finish** | `ENIG` (Electroless Nickel Immersion Gold) — flat pads for QFN-64 / X2QFN-12 / TQFP-144 |
| **Soldermask / Silkscreen** | `Matte Black` / `White` |
| **Min Track / Space** | `0.15 mm` / `0.13 mm` (6 mil / 5.1 mil) |
| **Min Via Drill / Pad** | `0.20 mm` / `0.40 mm` (no via-in-pad required) |
| **Assembly** | Single-sided Top SMT + Edge/THT Connectors (`JA`, `JB`, `JLOGIC`, `JCOM`, `JV`, `JMA`, `JTAG`, `JUPDI`, `JCOMP`) |

---

*Rootcastle Engineering & Innovation — [rootcastle.com](https://rootcastle.com) | [batuhanayribas.com](https://batuhanayribas.com)*
