<div align="center">

<a href="https://rootcastle.com">
  <img src="docs/images/rei-sa25-hero-banner.png" alt="Rootcastle REI-SA25 — Open-Source 6-Layer USB-C Mixed-Signal Bench Instrument" width="100%" />
</a>

<br />

# ROOTCASTLE REI-SA25

### **One USB-C Cable. One 6-Layer Matte-Black PCB. Three Real Bench Instruments.**

*An open-source **2× 100 MSPS 12-bit Oscilloscope**, **8-Channel ESD Logic Analyzer**, and **24-Bit Precision DMM** built around a **Lattice ECP5-25F FPGA** — authored as **Hardware-as-Code (`tscircuit`)** and compiled to native **KiCad 10**.*

<p>
  <a href="https://rootcastle.com"><img src="https://img.shields.io/badge/Brand-rootcastle.com-EBB94E?style=for-the-badge&logoColor=0B0F17" alt="Rootcastle" /></a>
  <a href="https://batuhanayribas.com"><img src="https://img.shields.io/badge/Designed%20by-Batuhan%20Ayribas-1E293B?style=for-the-badge" alt="Batuhan Ayribas" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT%20Open%20Hardware-3B82F6?style=for-the-badge" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/PCB-6--Layer%20ENIG%20184×104mm-111827?style=for-the-badge" alt="6-Layer ENIG PCB" />
  <img src="https://img.shields.io/badge/FPGA-Lattice%20ECP5--25F%20(Open%20Toolchain)-8B5CF6?style=for-the-badge" alt="Lattice ECP5-25F" />
  <img src="https://img.shields.io/badge/CAD-KiCad%2010%20%2B%20tscircuit-10B981?style=for-the-badge" alt="KiCad 10 + tscircuit" />
</p>

<p>
  <a href="#-3d-studio-render-gallery"><b>3D Gallery</b></a> •
  <a href="#-hardware-architecture--specs"><b>Architecture</b></a> •
  <a href="#-signal-integrity--6-layer-analysis"><b>SI &amp; Stackup</b></a> •
  <a href="#-manufacturing--cam-files"><b>Manufacturing &amp; BOM</b></a> •
  <a href="#-honest-engineering-status--release-gates"><b>DRC Audit</b></a> •
  <a href="#-roadmap--how-to-contribute"><b>Contribute</b></a>
</p>

</div>

---

> [!WARNING]
> **Engineering Prototype Status — Read Before Fabricating or Energizing**
>
> REI-SA25 is published with **complete, unmodified KiCad 10 independent DRC logs and verification gates**.
> - **Rev B2 (`pcb/REI-SA25_B2_populated.kicad_pcb`)** is a routed 6-layer engineering snapshot (`3,343` segments, `552` vias, full CAM preview package) with **`35` DRC violations and `71` opens** — **do not fabricate B2 as-is**.
> - **Rev B5R (`pcb/REI-SA25_B5_placement-fixed.kicad_pcb`)** is the **`0`-DRC placement-fixed baseline** (27 ADC terminations radially relocated + rounded USB-C GND lands) awaiting final 6-layer routing sign-off.
> - **Electrical Safety**: **Common USB GND · Low-Voltage Bench Only · NO Mains / NO CAT Rating.** See [`SECURITY.md`](SECURITY.md) and [`docs/POWER_TREE_AND_USB_C.md`](docs/POWER_TREE_AND_USB_C.md).

---

## Why REI-SA25 Exists

Most cheap USB bench tools compromise on analog front-ends, lock their FPGA bitstreams behind proprietary Windows-only blobs, and hide their PCB designs behind closed doors. Meanwhile, serious lab gear costs thousands of dollars and clutters your desk with three separate boxes.

**REI-SA25** puts genuine high-speed mixed-signal bench instrumentation into a single, completely inspectable, **open-source 6-layer board** you can read, simulate, route, reprogram with **Yosys + nextpnr-ecp5**, and build upon:

- **Real 100 MSPS Simultaneous Dual-Channel Scope**: Dual Amphenol BNC inputs, **Omron G6K** AC/DC & 1×/10× range relays, **1 GHz Analog Devices `ADA4817-1`** JFET buffers, **850 MHz TI `THS4541`** fully differential ADC drivers, and a **TI `ADS4225`** dual 12-bit 100 MSPS simultaneous-sampling ADC clocked by a dedicated 100 MHz differential oscillator.
- **100% Open-Toolchain FPGA Core**: Powered by a **Lattice `LFE5U-25F-7TG144C` (ECP5-25F)** with 24K LUTs, 1,008 kbit EBR, 32 Mbit SPI flash, JTAG, and an **FTDI `FT232H`** 60 MHz synchronous 245 FIFO over USB-C (480 Mbps High-Speed).
- **8-Channel ESD-Protected Logic Analyzer**: Right-angle 2×8 IDC header with interleaved GND returns, 8× ultra-low-capacitance `PESD5V0S1UL` ESD diodes, and an `SN74LVC244A` octal buffer.
- **True 24-Bit Precision Digital Multimeter**: Color-coded Cliff horizontal banana jacks (`COM`, `V/Ω`, `mA`), `Omron G6K` range/ohms relays, **TI `ADS1220`** 24-bit Delta-Sigma ADC, and a precision `2.048 V` `REF3020` reference.
- **Hardware-as-Code + Native KiCad 10**: Authored programmatically in TypeScript/JSX (`placement-source/instrument.circuit.tsx`) and exported with 288/288 3D STEP envelope models, independent KiCad 10 DRC evidence, and full CAM preview packages.

---

## 📸 3D Studio Render Gallery

All renders are raytraced directly from the native KiCad 10 board and 288 placed parametric STEP models with the target **Matte-Black Soldermask + ENIG Gold + White Silkscreen** finish.

<table>
  <tr>
    <td width="50%">
      <img src="docs/images/rei-sa25-iso-studio.png" alt="REI-SA25 Isometric 3D Studio Render" />
      <p align="center"><sub><b>Isometric Hero View</b> — 184 × 104 mm 6-layer matte-black ENIG board</sub></p>
    </td>
    <td width="50%">
      <img src="docs/images/rei-sa25-front-connectors.png" alt="REI-SA25 Front I/O Edge Render" />
      <p align="center"><sub><b>Front I/O Edge</b> — Dual Amphenol BNCs, 2×8 Logic IDC &amp; Cliff Banana Jacks</sub></p>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="docs/images/rei-sa25-core-macro.png" alt="REI-SA25 Capture Core Macro Render" />
      <p align="center"><sub><b>Capture Core Close-Up</b> — ECP5-25F TQFP-144, ADS4225 VQFN-64, FT232H &amp; USB-C</sub></p>
    </td>
    <td width="50%">
      <img src="docs/images/rei-sa25-bottom-studio.png" alt="REI-SA25 Bottom Layer Studio Render" />
      <p align="center"><sub><b>Bottom Layer</b> — Clean 100% single-sided top SMD assembly &amp; backplate silkscreen</sub></p>
    </td>
  </tr>
</table>

---

## 🧠 Hardware Architecture & Specs

<p align="center">
  <img src="docs/images/rei-sa25-annotated-architecture.png" alt="REI-SA25 Annotated Subsystem Floorplan" width="100%" />
</p>

### At-a-Glance Technical Specifications

| Subsystem | Key Silicon & Components | Engineering Highlights |
|---|---|---|
| **Oscilloscope Ch A & Ch B** *(62 parts)* | `2× Amphenol 031-5431` BNC · `4× Omron G6K-2F-Y` · `2× ADA4817-1` · `2× THS4541` | Relay-switched AC/DC coupling & 10:1 compensated `909k/101k` 0.1% divider; 1 GHz JFET buffer on `+5V/-4V`; 850 MHz fully differential ADC driver on `±2.5V` |
| **100 MSPS Digitizer** *(38 parts)* | `TI ADS4225IRGCR` · `Abracon AK3BDAF1-100.0000T` | Dual 12-bit 100 MSPS simultaneous sampling; `100 Ω` diff sample clock; 25× `22 Ω` 0402 radial source-termination resistors (Rev B5R) |
| **FPGA Capture Engine** *(35 parts)* | `Lattice LFE5U-25F-7TG144C` · `W25Q32JVSSIQ` · `Samtec JTAG` | 24K LUTs, 1,008 kbit EBR, 100% open-source Yosys / nextpnr-ecp5 flow, autonomous SPI flash boot |
| **Logic Analyzer** *(37 parts)* | `Würth 61201621721` 2×8 IDC · `8× PESD5V0S1UL` · `SN74LVC244A` | 8 ESD-protected digital inputs + dedicated `JCOMP` probe compensation PWM header + 4 status LEDs |
| **24-Bit Precision DMM** *(35 parts)* | `TI ADS1220IPWR` · `TI REF3020` (2.048 V) · `2× Omron G6K-2F-Y` · `Cliff FCR7350` | Color-coded `COM`/`V-Ω`/`mA` banana jacks, relay-switched V/Ω paths, `BAV21WS` clamping, 125 mA candidate fuse (`F1`) |
| **USB-C Host Interface** *(20 parts)* | `GCT USB4105` · `FTDI FT232HL` · `93LC66BT` · `2× PESD5V0S1UL` | `90 Ω` diff USB 2.0 High-Speed (480 Mbps), 60 MHz FT245 Synchronous FIFO bridge to FPGA |
| **Power Tree & Supervisor** *(61 parts)* | `TUSB320` + `ATtiny1604` + `TPS22917` · `4× TPS62130` · `TPS7A2018` · `2× LM27761` | Fail-closed Type-C 1.5 A / 3.0 A power gate; 7 rails (`+3.3V`, `+2.5V`, clean LDO `ADC_1V8`, `+1.8V`, `+1.1V`, `-4.0V`, `-2.5V`) with Coilcraft shielded inductors |
| **PCB Mechanical** | `184.0 × 104.0 × 1.60 mm` · `6-Layer FR-4` · `ENIG` | `288` components (`75` unique MPNs), `234` nets, `1,062` SMD pads, `46` PTH pads, `4× Ø3.2 mm` M3 mounting holes |

> Deep-dive signal chains, Mermaid block diagrams, and FPGA pin-bank mappings live in **[`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)** and **[`docs/POWER_TREE_AND_USB_C.md`](docs/POWER_TREE_AND_USB_C.md)**.

---

## ⚡ Signal Integrity & 6-Layer Analysis

### 1. Rev B2 → Rev B5R: Algorithmic Radial ADC Source Termination
In Rev B2, the 25× `22 Ω` 0402 series damping resistors (`R23`–`R47`) for the 100 MSPS parallel CMOS bus sat in a distant block southwest of `UADC`. In **Rev B5R** (`evidence/place-adc-b5.py`), **27 ADC-area components** (including clock termination `R48` and `ADC_VCM` cap `C23`) were radially relocated directly around `UADC`'s east, north, and west edges to minimize stub inductance and SSN, while `JUSB`'s outer GND SMD corners were rounded to `R = 0.21 mm` (`evidence/usb-pad-corner-fix.py`) to clear the NPTH alignment holes with **zero DRC rule relaxations**.

<p align="center">
  <img src="docs/images/rei-sa25-b2-vs-b5r-adc.png" alt="Rev B2 vs Rev B5R Radial ADC Source Termination Upgrade" width="100%" />
</p>

### 2. 6-Layer Dual-Unbroken-GND-Plane Copper Architecture
Every signal layer (`F.Cu`, `In2.Cu`, `In3.Cu`, `B.Cu`) is tightly coupled to an adjacent unbroken internal ground reference plane (`In1.Cu` or `In4.Cu`) with `0.5 mm` edge pullback, supporting `90 Ω ± 10%` (`USB_HS`) and `100 Ω ± 10%` (`SAMPLE_XO`) controlled differential impedance on standard 6-layer 1.6 mm stackups (e.g., JLCPCB `JLC06161H-3313`).

<p align="center">
  <img src="docs/images/rei-sa25-6layer-copper.png" alt="REI-SA25 6-Layer PCB Copper Architecture" width="100%" />
</p>

> Full stackup tables, impedance rules, and DFM details: **[`docs/SIGNAL_INTEGRITY_AND_STACKUP.md`](docs/SIGNAL_INTEGRITY_AND_STACKUP.md)**.

---

## 🏭 Manufacturing & CAM Files

Complete manufacturing preview packages (exported directly with **KiCad 10**) are organized under [`manufacturing/`](manufacturing/README.md) for CAM inspection, DFM review, SMT quoting, and mechanical integration:

| Deliverable | Rev B2 Routed Snapshot *(CAM Review)* | Rev B5R Placement Baseline *(0-DRC Placement)* |
|---|---|---|
| **Gerbers + Excellon Drill ZIP** | [`REI-SA25_B2_gerbers_and_drill_PREVIEW_ONLY.zip`](manufacturing/rev-b2-routed-snapshot/REI-SA25_B2_gerbers_and_drill_PREVIEW_ONLY.zip) | *Pending final 6-layer routing* |
| **Individual Gerbers & Drills** | [`gerbers/`](manufacturing/rev-b2-routed-snapshot/gerbers/) · [`drill/`](manufacturing/rev-b2-routed-snapshot/drill/) (incl. PDF drill map) | — |
| **Bill of Materials (BOM)** | [`Grouped`](manufacturing/rev-b2-routed-snapshot/bom/REI-SA25_B2_bom_grouped.csv) · [`Detailed`](manufacturing/rev-b2-routed-snapshot/bom/REI-SA25_B2_bom_detailed.csv) · [`JLCPCB`](manufacturing/rev-b2-routed-snapshot/bom/REI-SA25_B2_bom_jlcpcb.csv) | [`Grouped`](manufacturing/rev-b5r-placement-baseline/bom/REI-SA25_B5R_bom_grouped.csv) · [`Detailed`](manufacturing/rev-b5r-placement-baseline/bom/REI-SA25_B5R_bom_detailed.csv) · [`JLCPCB`](manufacturing/rev-b5r-placement-baseline/bom/REI-SA25_B5R_bom_jlcpcb.csv) |
| **Pick & Place (CPL)** | [`JLCPCB CPL`](manufacturing/rev-b2-routed-snapshot/cpl/REI-SA25_B2_cpl_jlcpcb.csv) · [`KiCad POS`](manufacturing/rev-b2-routed-snapshot/cpl/REI-SA25_B2_kicad_pos.csv) | [`JLCPCB CPL`](manufacturing/rev-b5r-placement-baseline/cpl/REI-SA25_B5R_cpl_jlcpcb.csv) · [`KiCad POS`](manufacturing/rev-b5r-placement-baseline/cpl/REI-SA25_B5R_kicad_pos.csv) |
| **IPC-D-356 Bare-Board Netlist** | [`REI-SA25_B2.d356`](manufacturing/rev-b2-routed-snapshot/ipc/REI-SA25_B2.d356) | — |
| **Fabrication & Placement PDFs** | [`REI-SA25_B2_fabrication_layers.pdf`](manufacturing/rev-b2-routed-snapshot/plots/REI-SA25_B2_fabrication_layers.pdf) | [`REI-SA25_B5R_placement_top.pdf`](manufacturing/rev-b5r-placement-baseline/plots/REI-SA25_B5R_placement_top.pdf) |
| **3D STEP Assembly (288 parts)** | [`pcb/REI-SA25_B2_populated.step`](pcb/REI-SA25_B2_populated.step) | [`REI-SA25_B5R_populated.step`](manufacturing/rev-b5r-placement-baseline/3d/REI-SA25_B5R_populated.step) |
| **Native KiCad 10 PCB** | [`pcb/REI-SA25_B2_populated.kicad_pcb`](pcb/REI-SA25_B2_populated.kicad_pcb) | [`pcb/REI-SA25_B5_placement-fixed.kicad_pcb`](pcb/REI-SA25_B5_placement-fixed.kicad_pcb) |

---

## 🔍 Honest Engineering Status & Release Gates

We believe open-source hardware should publish **real DRC evidence, not marketing hype**. Every metric below is backed by raw KiCad 10 JSON logs in [`evidence/`](evidence/):

| Verification Gate | Rev B2 Snapshot | Rev B5R Baseline | Target `v1.0` |
|---|---|---|---|
| **Placed Components & 3D Envelopes** | `288 / 288` | `288 / 288` | `288 / 288` (OEM CAD verified) |
| **Copper Routing** | `3,343` segs / `552` vias | Unrouted blank | Complete 6-layer routing |
| **KiCad 10 DRC Violations** | `35` (`29` clr, `4` hole, `2` h2h) | **`0`** *(placement/copper/hole/silk)* | **`0`** |
| **Unconnected Nets (Opens)** | `71` | `499` *(unrouted)* | **`0`** |
| **USB-C Supervisor Firmware (`TUSB320` + `ATtiny1604`)** | Spec contract only | Spec contract only | Bench-verified fail-closed |
| **Physical Hardware Bring-Up** | Not yet fabricated | Not yet fabricated | Bench-characterized |

---

## 📚 Engineering Documentation Index

| Document | Contents |
|---|---|
| **[`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)** | Full 8-subsystem architecture, Mermaid signal flow, FPGA pin-bank allocation & mechanical specs |
| **[`docs/POWER_TREE_AND_USB_C.md`](docs/POWER_TREE_AND_USB_C.md)** | 7-rail low-noise power tree, rail load map & `TUSB320`/`ATtiny1604` USB-C release gate |
| **[`docs/SIGNAL_INTEGRITY_AND_STACKUP.md`](docs/SIGNAL_INTEGRITY_AND_STACKUP.md)** | 6-layer reference-plane stackup, `90 Ω`/`100 Ω` diff rules, B5R radial ADC rework & USB pad DFM fix |
| **[`docs/DRC_AND_ROUTING_ANALYSIS.md`](docs/DRC_AND_ROUTING_ANALYSIS.md)** | Independent KiCad 10 DRC breakdown (`B2` vs `B5R`), copper statistics & `v1.0` sign-off checklist |
| **[`docs/BOM_ANALYSIS.md`](docs/BOM_ANALYSIS.md)** | Complete 288-component / 75-MPN Bill of Materials engineering breakdown |
| **[`manufacturing/README.md`](manufacturing/README.md)** | CAM package guide, JLCPCB/PCBWay target stackup parameters & pre-fab checklist |
| **[`evidence/USB_C_POWER_RELEASE_GATE.md`](evidence/USB_C_POWER_RELEASE_GATE.md)** | Independent TI `TUSB320` SLLSEN9F Rev F timing & dynamic current-refresh bench test gate |

---

## 📂 Repository Structure

```text
rei-sa25/
├── docs/                  # Deep-dive engineering analyses & high-res 3D studio renders
│   └── images/            # Matte-black ENIG 3D renders, callout maps & copper plots
├── manufacturing/         # CAM review packages (Gerbers, Drills, BOM, CPL, IPC-D-356, PDFs, STEP)
│   ├── rev-b2-routed-snapshot/
│   └── rev-b5r-placement-baseline/
├── pcb/                   # Native KiCad 10 boards (B2 & B5R) + 40 reusable STEP component models
├── placement-source/      # Hardware-as-Code tscircuit TSX source & design.json database
└── evidence/              # Independent KiCad 10 DRC JSON reports & Python automation scripts
```

---

## 🚀 Roadmap & How to Contribute

Want to help bring **REI-SA25 `v1.0`** onto benches around the world? Pull Requests and design reviews are warmly welcome! See **[`CONTRIBUTING.md`](CONTRIBUTING.md)** for full details:

- [ ] **Final B5R 6-Layer Routing (`0 DRC / 0 Opens`)** — Complete routing on `REI-SA25_B5_placement-fixed.kicad_pcb` preserving unbroken `In1.Cu`/`In4.Cu` GND planes.
- [ ] **Open-Source ECP5-25F Gateware** — Yosys + nextpnr-ecp5 Verilog/Amaranth capture engine, trigger core, ADS1220 SPI master & 60 MHz FT245 FIFO streamer.
- [ ] **USB-C Power Supervisor Firmware** — Fail-closed `ATtiny1604` firmware implementing [`USB_C_POWER_RELEASE_GATE.md`](evidence/USB_C_POWER_RELEASE_GATE.md) (or Rev C dynamic-current CC controller migration).
- [ ] **Analog Front-End SPICE Validation** — Bandwidth, flatness & step-response simulation of the `ADA4817-1` + `THS4541` signal chain.
- [ ] **OEM 3D CAD & Bench Enclosure** — Shielded aluminum / 3D-printed enclosure for the `184 × 104 mm` M3 mounting footprint.

---

## ⭐ Support Open-Source Test Equipment

If you want to see more **transparent, open-toolchain, Hardware-as-Code mixed-signal instruments** built in the open — **drop a ⭐ Star on this repo**, watch for `v1.0` silicon bring-up updates, and open an issue with your layout or schematic feedback!

<div align="center">

---

### Crafted by **[Rootcastle Engineering & Innovation](https://rootcastle.com)**

**Lead Architect & Designer:** [**Batuhan Ayribas**](https://batuhanayribas.com)

<a href="https://rootcastle.com"><b>rootcastle.com</b></a> &nbsp;•&nbsp;
<a href="https://batuhanayribas.com"><b>batuhanayribas.com</b></a> &nbsp;•&nbsp;
<a href="https://github.com/rootcastleco/rei-sa25"><b>github.com/rootcastleco/rei-sa25</b></a>

<sub>Released under the <a href="LICENSE">MIT License</a> · Low-Voltage Common-USB-GND Bench Instrument · No Mains / No CAT Rating</sub>

</div>
