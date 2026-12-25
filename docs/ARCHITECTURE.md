# Rootcastle REI-SA25 — System Architecture & Signal Chain Analysis

> **Designed by [Batuhan Ayribas](https://batuhanayribas.com) at [Rootcastle Engineering & Innovation](https://rootcastle.com)**

The **REI-SA25** is an open-source, single-board, USB-C powered **3-in-1 mixed-signal bench instrument** integrating a dual-channel 100 MSPS 12-bit oscilloscope, an 8-channel ESD-protected logic analyzer, and a 24-bit precision digital multimeter onto a compact **184 mm × 104 mm**, 6-layer matte-black ENIG PCB — authored as **Hardware-as-Code** (`tscircuit`) and compiled to native **KiCad 10**.

---

## 1. High-Level Block Diagram

```mermaid
flowchart LR
    subgraph ScopeAFE["Dual-Channel Oscilloscope AFE (Ch A & Ch B)"]
        BNC["2x Amphenol BNC<br/>031-5431 (JA, JB)"] --> Relays["Omron G6K-2F-Y<br/>AC/DC + 1x/10x Relays"]
        Relays --> Clamp["BAV21WS Clamps<br/>+ 909k/101k Divider"]
        Clamp --> JFET["ADA4817-1<br/>1 GHz JFET Buffer"]
        JFET --> FDA["THS4541<br/>Fully Diff Driver"]
    end

    subgraph DigCapture["High-Speed Digitization & FPGA Engine"]
        CLK["AK3BDAF1-100.0000T<br/>100 MHz Diff XO"] -->|"100Ω Diff Pair"| ADC["TI ADS4225<br/>Dual 12-bit 100 MSPS"]
        FDA -->|"Diff + AAF"| ADC
        ADC -->|"24-bit CMOS + CLKOUT<br/>(22Ω Source Term)"| FPGA["Lattice ECP5-25F<br/>LFE5U-25F-7TG144C<br/>(24K LUT / 1008 kb EBR)"]
        FLASH["W25Q32JVSSIQ<br/>32 Mbit SPI Flash"] <--> FPGA
        JTAG["2x5 JTAG Header<br/>Samtec TSW-105"] <--> FPGA
    end

    subgraph Logic["8-Channel Logic Analyzer"]
        IDC["2x8 IDC Header<br/>61201621721"] --> ESD["8x PESD5V0S1UL<br/>Ultra-Low-C ESD"]
        ESD --> BUF["SN74LVC244A<br/>Octal Bus Buffer"]
        BUF --> FPGA
    end

    subgraph DMM["24-Bit Precision DMM"]
        BAN["COM / V-Ω / mA<br/>Cliff FCR7350 Jacks"] --> DMMRLY["Omron G6K-2F-Y<br/>Range & Ω Relays + F1 125mA"]
        DMMRLY --> ADS1220["TI ADS1220<br/>24-Bit Delta-Sigma ADC"]
        REF["TI REF3020<br/>2.048V Precision Ref"] --> ADS1220
        ADS1220 <-->|"SPI + DRDY"| FPGA
    end

    subgraph HostUSB["USB-C High-Speed Interface & Power Supervisor"]
        USBC["USB-C Receptacle<br/>GCT USB4105"] -->|"90Ω Diff Pair + ESD"| FT232H["FTDI FT232HL<br/>480 Mbps Sync FIFO"]
        EEPROM["93LC66BT<br/>Config EEPROM"] <--> FT232H
        FT232H <-->|"8-bit 60 MHz FIFO"| FPGA
        USBC -->|"CC1/CC2"| TUSB["TI TUSB320<br/>Type-C CC Controller"]
        TUSB <-->|"I2C 0x60"| MCU["ATtiny1604<br/>Fail-Closed Supervisor"]
        MCU -->|"PA4 PWR_EN"| SW["TI TPS22917<br/>Load Switch -> 7 Rails"]
    end
```

---

## 2. Subsystem Engineering Breakdown

### 2.1 Dual-Channel Oscilloscope Front End (`Scope A` & `Scope B` — 62 Components)
Both oscilloscope channels are electrically symmetrical and physically isolated toward the top-left connector edge:
- **Connectors**: Dual board-edge right-angle Amphenol `031-5431` 50 Ω / Hi-Z BNC receptacles (`JA`, `JB`).
- **Relay Switching**: Four ultra-compact DPDT signal relays (`Omron G6K-2F-Y DC5`: `KAC`/`KAR` for Ch A, `KBC`/`KBR` for Ch B), driven by `2N7002` low-side NMOS transistors (`Q1`–`Q4`) with `1N4148WS` flyback diodes (`D1`, `D2`, `D5`, `D6`) under direct FPGA Bank 7 control (`A_AC_SEL`, `A_RANGE_SEL`, `B_AC_SEL`, `B_RANGE_SEL`).
- **Precision Attenuation & Compensation**: `909 kΩ` + `101 kΩ` 0.1% thin-film resistors (`RT0603BRD07909KL` / `RT0603BRD07101KL`) creating a compensated 10:1 divider network paired with C0G/NP0 compensation capacitors (`2.2 pF`, `18 pF`, `1.0 pF` Murata GRM188 series) and `100 nF / 50 V` AC-coupling capacitors (`C1`, `C9`).
- **Overvoltage Clamping**: Low-leakage `BAV21WS-7-F` clamping diodes (`D3`/`D4`, `D7`/`D8`) behind `330 Ω` series protection resistors (`R5`, `R16`).
- **High-Impedance Input Stage**: Analog Devices `ADA4817-1ACPZ-R7` (`UABUF`, `UBBUF`) — a 1 GHz, 4 nV/√Hz, ultra-low input bias current (2 pA) FastFET op-amp running on bipolar `VBUS_SW` (+5 V nominal) and `NEG4` (-4 V) rails for clean DC-coupled headroom.
- **Single-Ended to Differential ADC Driver**: Texas Instruments `THS4541IRGTR` (`UAFDA`, `UBFDA`) — an 850 MHz, ultra-low-distortion fully differential amplifier running on `P2V5` / `N2V5` (±2.5 V) with common-mode voltage locked directly to `ADC_VCM` from the ADS4225, feeding a `49.9 Ω` + `47 pF C0G` differential anti-aliasing filter right into the ADC inputs.

### 2.2 Dual 100 MSPS 12-Bit Digitizer (`ADC` — 38 Components)
- **Converter**: Texas Instruments `ADS4225IRGCR` (`UADC`, VQFN-64) — dual-channel, 12-bit, simultaneous-sampling pipeline ADC rated up to 125 MSPS, operated at **100 MSPS** in parallel CMOS two's-complement mode (`RESET` strapped high, `SEN`/`SCLK` low).
- **Low-Jitter Sample Clock**: Abracon `AK3BDAF1-100.0000T` (`XADC`) 100.000 MHz differential oscillator routed as a length-matched `100 Ω ± 10%` differential pair (`CLK_P`/`CLK_N`, AC-coupled via `C25`/`C26` with `100 Ω` termination `R48`).
- **Source Series Termination (B5R Upgrade)**: 25 × `22 Ω` 0402 series damping resistors (`R23`–`R47`) across all 24 parallel CMOS data lines (`ADC_A[0..11]`, `ADC_B[0..11]`) and `SAMPLE_CLK`. In **Rev B5R**, all 25 resistors plus `C23`/`R48` were radially relocated directly adjacent to the `UADC` package perimeter to minimize stub inductance and ringing.

### 2.3 FPGA Capture & Trigger Core (`Capture` — 35 Components)
- **FPGA**: Lattice Semiconductor `LFE5U-25F-7TG144C` (`UFPGA`, TQFP-144) — 24K LUTs, 56 × 18×18 multipliers, and **1,008 kbit** of internal Embedded Block RAM (EBR), fully supported by the open-source **Yosys + nextpnr-ecp5 + Project Trellis** toolchain!
- **Configuration & Debug**: Winbond `W25Q32JVSSIQ` 32 Mbit SPI flash (`UFLASH`) for autonomous bitstream boot, plus a standard 2×5 2.54 mm JTAG header (`JTAG`, Samtec `TSW-105-07-G-D`) for live programming and debugging.
- **Pin-Bank Allocation** (from `placement-source/src/design.json`):
  - **Bank 7**: Scope relay controls (`A/B_AC_SEL`, `A/B_RANGE_SEL`), DMM SPI (`DMM_SCLK`, `DMM_CS_N`, `DMM_DIN`, `DMM_DOUT`, `DMM_DRDY_N`), DMM relays (`DMM_OHM_SEL`, `DMM_RNG_SEL`), probe compensation PWM (`COMP_PWM`).
  - **Bank 6**: 8-channel Logic Analyzer inputs (`LOGIC0`–`LOGIC7`) and status indicators.
  - **Banks 2 / 3**: High-speed 1.8 V parallel CMOS ADC capture buses (`ADC_A0`–`ADC_A11`, `ADC_B0`–`ADC_B11`, `SAMPLE_CLK`).
  - **Bank 0 / 1**: FT232H synchronous 245 FIFO interface (`FIFO_D0`–`FIFO_D7`, `FIFO_CLK`, `FIFO_RXF_N`, `FIFO_TXE_N`, `FIFO_RD_N`, `FIFO_WR_N`, `FIFO_OE_N`) and SPI flash configuration bus.

### 2.4 8-Channel Logic Analyzer & Probe Comp (`Logic` — 37 Components)
- **Connector**: Right-angle shrouded 2×8 2.54 mm IDC header (`JLOGIC`, Würth `61201621721`) providing 8 signal lines paired with interleaved ground return pins.
- **Input Protection & Buffering**: Eight individual ultra-low-capacitance unidirectional ESD diodes (`PESD5V0S1UL,315`, `D9`–`D16`) protecting an octal Schmitt/bus buffer (`SN74LVC244APWR`, `ULOG`) before entering FPGA Bank 6.
- **Probe Compensation & Status**: Dedicated 1×2 probe compensation output header (`JCOMP`, driven by FPGA `COMP_PWM`) and four `0603` green status LEDs (`LED1`–`LED4`, `LTST-C190KGKT`).

### 2.5 24-Bit Precision Digital Multimeter (`DMM` — 35 Components)
- **Terminals**: Three color-coded horizontal PCB banana jacks (`Cliff FCR7350B` Black `JCOM`, `FCR7350R` Red `JV`, `FCR7350Y` Yellow `JMA`).
- **Digitizer & Reference**: Texas Instruments `ADS1220IPWR` (`UDMM`) 24-bit Delta-Sigma ADC with integrated PGA, internal mux, and matched current sources, anchored by a precision `2.048 V` `REF3020AIDBZR` (`UREF`) voltage reference.
- **Range Switching & Protection**: Two `Omron G6K-2F-Y` DPDT relays (`KDMMV`, `KDMMR`) for voltage divider / resistance-mode switching, six `BAV21WS` clamp diodes (`D20`, `D21`, `D23`–`D26`), and a `125 mA` 1206 candidate fuse (`F1`, `0466.125NRHF`) on the `mA` shunt path (designed for low-voltage bench measurements ≤ 100 mA — **not mains / CAT rated**).

### 2.6 High-Speed USB 2.0 Host Bridge (`USB` — 20 Components)
- **Connector**: GCT `USB4105-GF-A-060` 16-pin USB Type-C receptacle (`JUSB`), protected on `USB_DP`/`USB_DM` by `PESD5V0S1UL` ESD diodes (`D17`, `D18`).
- **Bridge IC**: FTDI `FT232HL-REEL` (`UUSB`, LQFP-48) clocked by a 12.000 MHz crystal (`ABM8-12.000MHZ-B2-T`, `XUSB`) with external `93LC66BT-I/SN` EEPROM (`UEE`) to configure **FT245 Synchronous FIFO mode** (60 MHz clock, up to ~40 MB/s sustained host streaming over USB 2.0 High-Speed).

---

## 3. Physical & Mechanical Specifications

| Parameter | Specification |
|---|---|
| **Board Dimensions** | `184.0 mm × 104.0 mm` (`19,136 mm²`) |
| **Layer Count & Thickness** | `6-Layer FR-4`, `1.60 mm` nominal |
| **Finish & Soldermask** | Matte Black Soldermask, White Silkscreen, ENIG Gold |
| **Mounting Holes** | `4 × Ø 3.2 mm` NPTH (M3) at `(±85 mm, ±45 mm)` from center |
| **Component Count** | `288` placed electrical components (`75` unique BOM line items) |
| **Assembly Side** | Single-sided Top SMD + Edge/Vertical THT connectors (`0` bottom components) |
| **Total Pads / Holes** | `1,062` SMD pads, `46` PTH pads, `18` NPTH holes |
| **Electrical Nets** | `234` unique nets |
| **Design Source** | `tscircuit` TypeScript/JSX (`placement-source/instrument.circuit.tsx`) → Native KiCad 10 |

---

*Rootcastle Engineering & Innovation — [rootcastle.com](https://rootcastle.com) | [batuhanayribas.com](https://batuhanayribas.com)*
