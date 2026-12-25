# 6-Layer PCB Stackup & Signal Integrity Analysis

> **Designed by [Batuhan Ayribas](https://batuhanayribas.com) at [Rootcastle Engineering & Innovation](https://rootcastle.com)**

---

## 1. 6-Layer Reference-Plane Stackup (`1.60 mm` FR-4, ENIG)

To isolate high-speed digital switching noise (100 MHz CMOS ADC bus, 60 MHz FT232H FIFO, 480 Mbps USB HS) from the 1 GHz JFET oscilloscope front-ends and 24-bit microvolt DMM circuitry, REI-SA25 uses a **6-layer, dual-unbroken-GND-plane** architecture:

```
┌────────────────────────────────────────────────────────────────────────────┐
│  L1  F.Cu     (1 oz / 35 µm)   Primary Component Placement & Critical Sig  │
├───────────────────────────────── Prepreg (~0.11 mm, εr ≈ 4.5) ─────────────┤
│  L2  In1.Cu   (1 oz / 35 µm)   UNBROKEN SOLID GND PLANE (0.5 mm edge pull) │
├───────────────────────────────── Core (~0.55 mm, FR-4) ────────────────────┤
│  L3  In2.Cu   (1 oz / 35 µm)   Internal Signal / Power Distribution        │
├───────────────────────────────── Prepreg (~0.18 mm, FR-4) ─────────────────┤
│  L4  In3.Cu   (1 oz / 35 µm)   Internal Signal / Power Distribution        │
├───────────────────────────────── Core (~0.55 mm, FR-4) ────────────────────┤
│  L5  In4.Cu   (1 oz / 35 µm)   UNBROKEN SOLID GND PLANE (0.5 mm edge pull) │
├───────────────────────────────── Prepreg (~0.11 mm, εr ≈ 4.5) ─────────────┤
│  L6  B.Cu     (1 oz / 35 µm)   Secondary Routing & Backplate Silkscreen    │
└────────────────────────────────────────────────────────────────────────────┘
```

### Why This Stackup Matters
- Every single signal layer (`F.Cu`, `In2.Cu`, `In3.Cu`, `B.Cu`) is **immediately adjacent** to a solid, continuous `GND` plane (`In1.Cu` or `In4.Cu`), providing tight return-current coupling and well-defined microstrip/stripline impedance.
- Both internal GND planes are specified as `unbroken` with `0.5 mm` board-edge pullback (`instrument.circuit.tsx`), eliminating slot antennas and split-plane return-path discontinuities.
- **Target Fab Compatibility**: Compatible with standard 6-layer impedance-controlled stackups such as **JLCPCB `JLC06161H-3313`** (1.6 mm, 1 oz outer, 0.5 oz or 1 oz inner, ENIG gold, matte-black soldermask).

---

## 2. High-Speed Differential Pairs & Design Rules

From `placement-source/instrument.circuit.tsx` and `pcb/REI-SA25_B5_placement-fixed.kicad_dru`:

| Constraint / Net Group | Specification | Implementation |
|---|---|---|
| **USB 2.0 High-Speed (`USB_HS`)** | `90 Ω ± 10%` (`90 ± 9 Ω`) differential, max skew `0.5 mm` | `JUSB (A6/A7)` → `UUSB (7/6)`, `0.18 mm` coupled gap |
| **100 MHz Sample Clock (`SAMPLE_XO`)** | `100 Ω ± 10%` (`100 ± 10 Ω`) differential, max skew `0.5 mm` | `XADC` → AC-coupling `C25/C26` → `UADC (25/26)` + `R48` 100 Ω |
| **Minimum Trace Width** | `0.15 mm` (~6 mil) | Enforced in `.kicad_dru` & `.kicad_pro` |
| **Minimum Signal Clearance** | `0.13 mm` (~5.1 mil) | Enforced in `.kicad_dru` (`A0 design signal clearance`) |
| **Board Edge Copper Clearance** | `0.20 mm` (signal) / `0.50 mm` (GND pours) | Enforced in `.kicad_dru` & `instrument.circuit.tsx` |
| **Via Geometry** | `0.40 mm` pad / `0.20 mm` drill (`0.10 mm` annular ring) | Through-hole vias; **via-in-pad disabled** |
| **Hole-to-Copper Clearance** | `0.20 mm` | Enforced in board setup constraints |

---

## 3. Rev B5R Signal Integrity Upgrade: Radial ADC Source Termination

In the initial **Rev B2** layout, the 25 × `22 Ω` 0402 series source-termination resistors (`R23`–`R47`) for the dual 12-bit 100 MSPS parallel CMOS bus (`ADS4225 → ECP5-25F`) were grouped in a single distant rectangular block south-west of `UADC`. At 100 MHz edge rates, long un-terminated stubs between the ADC output drivers and their series damping resistors degrade signal integrity and increase simultaneous switching noise (SSN).

In **Rev B5R** (`evidence/place-adc-b5.py`, `pcb/B5-placement-changes.csv`), **27 ADC-area components** were algorithmically re-placed and oriented radially right against their corresponding `UADC` package edges:

| Group | Components Relocated | Engineering Effect |
|---|---|---|
| **East Perimeter (0°)** | `R23`–`R28` (6 resistors) | Positioned `1.5–4.5 mm` directly adjacent to east-side `UADC` data pins |
| **North Perimeter (90°)** | `R29`–`R36`, `R47` (9 resistors) | Rotated 90° and fanned radially along the north `UADC` edge facing `UFPGA` |
| **West Perimeter (180°)** | `R37`–`R46` (10 resistors) | Rotated 180° directly along the west `UADC` output pins |
| **Clock & VCM Support** | `R48` (100 Ω diff term), `C23` (VCM decoupling) | Moved immediately adjacent to `UADC` bottom-edge clock (`CLKP/CLKM`) and `VCM` pins |

---

## 4. Physical Artwork DFM Fix: USB-C GND Land Corner Rounding

In **Rev B2**, the rectangular outer GND shield SMD lands (`0.60 mm × 1.15 mm`) on `JUSB` (`USB4105-GF-A-060`) triggered a `0.190 mm` / `0.175 mm` hole-clearance violation against the adjacent `0.65 mm` NPTH connector alignment holes (design rule: `0.200 mm`).

Rather than relaxing DRC rules or shrinking the connector alignment holes, **Rev B5R** (`evidence/usb-pad-corner-fix.py`) applied a surgical geometry correction:
- Converted only the two affected `GND` SMD pads on `JUSB` to `ROUNDRECT` with a **`0.21 mm` corner radius** (`ratio = 0.35`).
- Preserved the exact `0.60 × 1.15 mm` nominal land envelope, pad center, NPTH hole center, and NPTH diameter.
- **Result**: Eliminated the USB hole-clearance DRC error with **zero DRC rule relaxations** (solderability to be confirmed against the exact fab/assembly stencil process).

---

*Rootcastle Engineering & Innovation — [rootcastle.com](https://rootcastle.com) | [batuhanayribas.com](https://batuhanayribas.com)*
