# Bill of Materials (BOM) Engineering Breakdown

> **Designed by [Batuhan Ayribas](https://batuhanayribas.com) at [Rootcastle Engineering & Innovation](https://rootcastle.com)**

Machine-readable CSV BOMs (Grouped, Detailed, and JLCPCB SMT-ready) are located in:
- [`manufacturing/rev-b5r-placement-baseline/bom/`](../manufacturing/rev-b5r-placement-baseline/bom/) *(Recommended baseline)*
- [`manufacturing/rev-b2-routed-snapshot/bom/`](../manufacturing/rev-b2-routed-snapshot/bom/)

---

## 1. Subsystem Component Summary

| Subsystem | Total Parts | Key Silicon & Electromechanical Components |
|---|---:|---|
| **Power** | 61 | `4× TPS62130RGTR`, `2× LM27761DSGR`, `TPS7A2018PDBVR`, `TLV75533PDBVR`, `TPS22917DBVR`, `TUSB320IRWBR`, `ATTINY1604-SSNR`, `4× Coilcraft XAL4020-222MEC` |
| **ADC** | 38 | `TI ADS4225IRGCR` (Dual 12-bit 100 MSPS), `AK3BDAF1-100.0000T` (100 MHz Diff XO), `25× 22 Ω 0402` source terminations |
| **Logic** | 37 | `SN74LVC244APWR`, `8× PESD5V0S1UL`, Würth `61201621721` 2×8 IDC, `JCOMP` 1×2 header, `4× LTST-C190KGKT` LEDs |
| **Capture** | 35 | `Lattice LFE5U-25F-7TG144C` (ECP5-25F FPGA), `W25Q32JVSSIQ` (32 Mbit Flash), `Samtec TSW-105-07-G-D` (JTAG) |
| **DMM** | 35 | `TI ADS1220IPWR` (24-bit ADC), `TI REF3020AIDBZR` (2.048 V Ref), `2× Omron G6K-2F-Y`, `3× Cliff FCR7350` Banana Jacks, `F1` 125 mA Fuse |
| **Scope A** | 31 | Amphenol `031-5431` BNC, `2× Omron G6K-2F-Y`, `ADA4817-1ACPZ-R7`, `THS4541IRGTR`, `909k/101k` 0.1% divider |
| **Scope B** | 31 | Amphenol `031-5431` BNC, `2× Omron G6K-2F-Y`, `ADA4817-1ACPZ-R7`, `THS4541IRGTR`, `909k/101k` 0.1% divider |
| **USB** | 20 | GCT `USB4105-GF-A-060`, `FTDI FT232HL-REEL`, `93LC66BT-I/SN`, `ABM8-12.000MHZ-B2-T`, `2× PESD5V0S1UL` |
| **Total** | **288** | **75 unique BOM line items · 100% single-sided top placement** |

---

## 2. Passive & Package Distribution

| Category | Count | Packages Used |
|---|---:|---|
| Resistors (`R`) | 110 | `0402` (25× ADC source terms), `0603` (precision & general), `1206` / `2512` (DMM shunts/dividers) |
| Capacitors (`C`) | 96 | `0603` (C0G/NP0 compensation & decoupling), `0805` (bulk & 50 V AC coupling), `1206` (power bulk) |
| Active ICs, Relays & Connectors | 47 | TQFP-144, VQFN-64, LQFP-48, WQFN-16, RGT-16, LFCSP-8, TSSOP-20/16, SOIC-14/8, WDFN-8, X2QFN-12, SOT-23/5/6 |
| Diodes (`diode`) | 26 | `SOD-882` (10× ESD), `SOD-323` (10× BAV21WS clamps + 6× 1N4148WS flyback) |
| Inductors (`L`) | 4 | Coilcraft `XAL4020-222MEC` (4.0 × 4.0 × 2.1 mm shielded) |
| LEDs (`LED`) | 4 | `0603` green (`LTST-C190KGKT`) |
| Fuses (`F`) | 1 | `1206` (`0466.125NRHF` — verify interrupt rating before fab) |

---

## 3. Core Active Silicon Reference Table

| RefDes | Part Number (MPN) | Manufacturer | Function | Package |
|---|---|---|---|---|
| `UFPGA` | `LFE5U-25F-7TG144C` | Lattice Semiconductor | 24K LUT / 1008 kb EBR FPGA | TQFP-144 (20×20 mm) |
| `UADC` | `ADS4225IRGCR` | Texas Instruments | Dual 12-bit 100/125 MSPS ADC | VQFN-64 (9×9 mm) |
| `UABUF`, `UBBUF` | `ADA4817-1ACPZ-R7` | Analog Devices | 1 GHz FastFET JFET Input Buffer | LFCSP-8 (3×3 mm) |
| `UAFDA`, `UBFDA` | `THS4541IRGTR` | Texas Instruments | 850 MHz Fully Differential ADC Driver | VQFN-16 (3×3 mm) |
| `UDMM` | `ADS1220IPWR` | Texas Instruments | 24-bit 2 kSPS Delta-Sigma ADC | TSSOP-16 |
| `UREF` | `REF3020AIDBZR` | Texas Instruments | 2.048 V 0.2% Precision Voltage Ref | SOT-23-3 |
| `UUSB` | `FT232HL-REEL` | FTDI | USB 2.0 High-Speed Sync FIFO Bridge | LQFP-48 (7×7 mm) |
| `ULOG` | `SN74LVC244APWR` | Texas Instruments | Octal Logic Input Buffer | TSSOP-20 |
| `UCC` | `TUSB320IRWBR` | Texas Instruments | USB Type-C CC Logic Controller | X2QFN-12 (1.6×1.6 mm) |
| `UPOWER` | `ATTINY1604-SSNR` | Microchip | Fail-Closed USB-C Power Supervisor | SOIC-14 |
| `USW` | `TPS22917DBVR` | Texas Instruments | 2 A Low-Ron Load Switch | SOT-23-6 |
| `UP3V3`..`UCORE1V1` | `TPS62130RGTR` (×4) | Texas Instruments | 3 A 17 V Sync Step-Down Buck | WQFN-16 (3×3 mm) |
| `UADCLDO` | `TPS7A2018PDBVR` | Texas Instruments | 1.8 V Ultra-Low-Noise LDO | SOT-23-5 |
| `UNEG4`, `UNEG25` | `LM27761DSGR` (×2) | Texas Instruments | Regulated Inverting Charge Pump | WDFN-8 (2×2 mm) |
| `XADC` | `AK3BDAF1-100.0000T` | Abracon | 100 MHz Low-Jitter Diff Oscillator | 3225 6-pin |
| `KAC`..`KDMMR` | `G6K-2F-Y DC5` (×6) | Omron | Low-Signal Surface-Mount DPDT Relay | 10×6.5×5.2 mm SMD |

---

*Rootcastle Engineering & Innovation — [rootcastle.com](https://rootcastle.com) | [batuhanayribas.com](https://batuhanayribas.com)*
