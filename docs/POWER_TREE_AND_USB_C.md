# Power Tree & USB-C Power Supervisor Engineering Analysis

> **Designed by [Batuhan Ayribas](https://batuhanayribas.com) at [Rootcastle Engineering & Innovation](https://rootcastle.com)**

Powering a mixed-signal instrument containing a 100 MSPS dual ADC, an ECP5 FPGA, 6 electromechanical relays, high-speed JFET/differential amplifiers, and bipolar analog rails from a single **USB Type-C** cable requires strict power-domain separation and fail-closed source negotiation.

---

## 1. Complete 7-Rail Power Architecture

```mermaid
flowchart TD
    VBUS["USB-C VBUS (5.0 V)"] --> UAON["UAON: TLV75533P<br/>Always-On 3.3 V LDO"]
    UAON --> AON3V3["AON3V3 (3.3 V Always-On)"]
    AON3V3 --> UCC["UCC: TUSB320IRWBR<br/>Type-C CC Controller (I2C 0x60)"]
    AON3V3 --> UPOWER["UPOWER: ATtiny1604<br/>Fail-Closed Power Supervisor"]

    VBUS --> USW["USW: TPS22917 Load Switch<br/>(Default OFF via PA4 Pulldown)"]
    UPOWER -->|"PA4: PWR_EN<br/>Only if 1.5 A or 3.0 A Freshly Qualified"| USW

    USW --> VBUSSW["VBUS_SW (~4.5–5.0 V Switched Bus)<br/>Relays, ADA4817 +, REF3020, FT232H"]

    VBUSSW --> UP3V3["UP3V3: TPS62130 Buck<br/>+ Coilcraft XAL4020 2.2 µH"] --> P3V3["P3V3 (+3.3 V)<br/>FPGA I/O, Flash, Logic, XOs"]
    VBUSSW --> UP2V5["UP2V5: TPS62130 Buck<br/>+ Coilcraft XAL4020 2.2 µH"] --> P2V5["P2V5 (+2.5 V)<br/>THS4541 +, ADS1220 +, LDO In"]
    P2V5 --> UADCLDO["UADCLDO: TPS7A2018P<br/>Ultra-Low-Noise LDO"] --> ADC1V8["ADC_1V8 (+1.8 V Clean Analog)<br/>ADS4225 AVDD / DRVDD"]
    VBUSSW --> UD1V8["UD1V8: TPS62130 Buck<br/>+ Coilcraft XAL4020 2.2 µH"] --> D1V8["D1V8 (+1.8 V Digital)<br/>FPGA ADC Banks & AUX"]
    VBUSSW --> UCORE["UCORE1V1: TPS62130 Buck<br/>+ Coilcraft XAL4020 2.2 µH"] --> CORE1V1["CORE1V1 (+1.1 V)<br/>ECP5-25F FPGA Core"]
    VBUSSW --> UNEG4["UNEG4: LM27761<br/>Low-Noise Inverting Charge Pump"] --> NEG4["NEG4 (-4.0 V)<br/>ADA4817-1 Negative Supply"]
    VBUSSW --> UNEG25["UNEG25: LM27761<br/>Low-Noise Inverting Charge Pump"] --> N2V5["N2V5 (-2.5 V)<br/>THS4541 & ADS1220 Negative Supply"]
```

---

## 2. Rail-by-Rail Component & Isolation Summary

| Rail Net | Nominal Voltage | Regulator IC | Topology | Primary Loads | Connected Pins |
|---|---|---|---|---|---|
| `AON3V3` | `+3.3 V` (Always-On) | `TLV75533PDBVR` (`UAON`) | LDO | `TUSB320` CC controller, `ATtiny1604` supervisor | 10 |
| `VBUS_SW` | `+5.0 V` (Gated) | `TPS22917DBVR` (`USW`) | Slew-limited Load Switch | 6× Omron G6K relays, `ADA4817-1` (+), `REF3020`, `FT232H`, all downstream converters | 53 |
| `P3V3` | `+3.3 V` | `TPS62130RGTR` (`UP3V3`) | 2.5 MHz Sync Buck (`2.2 µH`) | FPGA Bank I/O, `W25Q32` flash, `SN74LVC244A`, clocks, LEDs | 36 |
| `P2V5` | `+2.5 V` | `TPS62130RGTR` (`UP2V5`) | 2.5 MHz Sync Buck (`2.2 µH`) | `THS4541` (+), `ADS1220` (+), `UADCLDO` input | 33 |
| `ADC_1V8` | `+1.8 V` (Low-Noise) | `TPS7A2018PDBVR` (`UADCLDO`) | Post-Buck Ultra-Low-Noise LDO | `ADS4225` 100 MSPS ADC clean supply | 10 |
| `D1V8` | `+1.8 V` (Digital) | `TPS62130RGTR` (`UD1V8`) | 2.5 MHz Sync Buck (`2.2 µH`) | ECP5-25F 1.8 V CMOS I/O banks | 14 |
| `CORE1V1` | `+1.1 V` | `TPS62130RGTR` (`UCORE1V1`) | 2.5 MHz Sync Buck (`2.2 µH`) | ECP5-25F FPGA core logic & EBR | 17 |
| `NEG4` | `-4.0 V` | `LM27761DSGR` (`UNEG4`) | Regulated Inverting Charge Pump | `ADA4817-1` Ch A & Ch B negative rail | 11 |
| `N2V5` | `-2.5 V` | `LM27761DSGR` (`UNEG25`) | Regulated Inverting Charge Pump | `THS4541` Ch A/B & `ADS1220` negative rail | 18 |

### Key Low-Noise Mixed-Signal Choices
1. **Dedicated Post-Regulated `ADC_1V8`**: Instead of feeding the 12-bit 100 MSPS `ADS4225` directly from the `D1V8` switching buck, `ADC_1V8` is derived from `P2V5` through a `TPS7A2018PDBVR` ultra-low-noise (6.5 µVrms) LDO to preserve SNR and SFDR.
2. **Shielded Magnetic Components**: All four `TPS62130` buck converters use shielded `Coilcraft XAL4020-222MEC` (2.2 µH) molded inductors positioned in the lower-right power quadrant, physically separated from the top-left high-impedance scope AFE.
3. **Regulated Inverting Charge Pumps**: Dual `LM27761DSGR` integrated LDO-post-regulated charge pumps generate clean `-4.0 V` and `-2.5 V` bipolar rails without external coupled inductors.

---

## 3. Independent USB-C Power Supervisor Release Gate

> ⚠️ **Engineering Release Gate Status**: Firmware is currently a **specification contract** (not yet compiled or bench-tested on physical silicon). See also [`evidence/USB_C_POWER_RELEASE_GATE.md`](../evidence/USB_C_POWER_RELEASE_GATE.md).

### Why This Gate Exists
- The Rev A0 estimated full-instrument load is **~1.11 A at 4.5 V** (~5.0 W worst-case with relays and FPGA active).
- Therefore, REI-SA25 is **strictly qualified for USB Type-C data-capable sources advertising 1.5 A or 3.0 A**. Default 500 mA / 900 mA USB-C ports or legacy USB-A-to-C adapters **must not** energize `VBUS_SW`.
- On hardware reset, `PA4` (`PWR_EN`) on `ATtiny1604` (`UPOWER`) is externally pulled low, keeping `TPS22917` (`USW`) **fail-closed OFF**.

### Critical TI TUSB320 Datasheet Requirement (SLLSEN9F, Rev F)
The `TUSB320IRWBR` (`UCC`, strapped UFP/SNK-only, 7-bit I²C address `0x60`) samples `CURRENT_MODE_DETECT` (`0x08[5:4]`) **at initial attach**. Simply re-reading `0x08` over I²C does **not** detect a dynamic current downgrade from a still-attached source:
- **Exact bit decoding of `0x08[5:4]`** (must be decoded explicitly, never compared ordinally):
  - `00` → Default current (500/900 mA) → **KEEP OFF**
  - `01` → Medium (1.5 A) → **ELIGIBLE**
  - `10` → 500 mA Accessory → **KEEP OFF**
  - `11` → High (3.0 A) → **ELIGIBLE**
- **Qualification Preconditions**: Require `0x09[7:6] = 10` (`Attached.SNK`), `0x08[3:1] = 000` (no accessory), valid VBUS, and a fresh qualified reading before asserting `PWR_EN`.
- **Dynamic Refresh Trade-off**: Triggering `0x0A` bit 3 (`I2C_SOFT_RESET`, max 95 ms reset + debounce) requires turning `VBUS_SW` OFF prior to refresh. Because `VBUS_SW` feeds `FT232H`/`UFPGA`, periodic refresh can interrupt USB streaming. **Uninterrupted continuous capture during source-current downgrades is not yet established**; if dynamic current tracking without USB interruption is required for v1.0 production, a CC controller with autonomous continuous dynamic current-change interrupts (e.g., `FUSB302B` / `TCPC` class) should be evaluated in the next electrical revision.

### Mandatory Pre-Release Bench Test Matrix
| Test Case | Required Acceptance Criteria |
|---|---|
| Default 500/900 mA or legacy USB-A-to-C attach (both orientations) | `VBUS_SW` stays OFF; always-on draw remains within default USB budget |
| 1.5 A / 3.0 A Type-C attach (both orientations) | Only fresh valid `Attached.SNK` enables `USW`; inrush & steady current within limit |
| Dynamic downgrade (`3 A → default` / `1.5 A → default`) while capturing | Gate disables or draw drops within spec response window; capture CC/VBUS/PA4 waveforms |
| I²C timeout, NACK, brownout, watchdog reset, or cable detach | Immediate fail-closed `VBUS_SW` OFF with zero backfeed |
| VBUS droop, thermal soak, and USB suspend | Verified on physical prototype before claiming continuous full-power operation |

---

*Rootcastle Engineering & Innovation — [rootcastle.com](https://rootcastle.com) | [batuhanayribas.com](https://batuhanayribas.com)*
