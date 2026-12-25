# SA-25 USB-C power supervisor — independent release gate

**Status: unchecked in hardware; firmware is a contract (not compiled/tested).** This is a release-blocking verification item, independent of PCB DRC.

BOM UCC: TUSB320IRWBR, UPOWER: ATTINY1604-SSNR, USW: TPS22917DBVR. Existing PCB straps PORT and ADDR low; 7-bit I2C address 0x60, UFP/SNK-only. PA4 controls VBUS_SW; external pulldown defaults it OFF. The A0 estimated load is approximately 1.11 A at 4.5 V, so the full instrument is explicitly qualified only for Type-C data-capable sources advertising 1.5 A or 3 A. Default-current or legacy USB-A-to-C sources cannot power the full instrument.

TI TUSB320 datasheet SLLSEN9F (Rev F), §7.3.1.2, Table 7-7, §6 timing: https://www.ti.com/lit/ds/symlink/tusb320.pdf#page=11 . The exact part samples advertised current at initial attach. Periodic I2C_SOFT_RESET is **required** to refresh that register on a still-attached source, not optional polling. A repeated register read does not prove fresh advertisement. Explicitly decode 0x08[5:4]: 00 default -> OFF; 01 medium/1.5 A -> eligible; 10 500 mA accessory -> OFF; 11 high/3 A -> eligible. Require 0x09[7:6]=10 (Attached.SNK), no accessory (0x08[3:1]=000), valid VBUS, and a fresh qualified state before enabling. Do not interpret this field as an ordinal comparison or confuse it with CURRENT_MODE_ADVERTISE.

The 0x0A I2C_SOFT_RESET bit 3 is self-clearing; reset listed maximum 95 ms, plus re-attach/debounce and valid-state acquisition. Set gate OFF before refreshing, and keep OFF until freshly qualified. If OFF gates FT232H/FPGA, refresh can interrupt streaming and USB enumeration; uninterrupted capture is **not established**. Do not invent a polling interval. Define and verify the maximum permissible response time to a lower current advertisement using the applicable USB Type-C revision, source behavior, measured firmware latency and rail current decay. If this cannot be met while maintaining the intended data path, choose a CC controller with documented dynamic current detection and revise the electrical/power architecture before release. Do not simply extend refresh time to avoid USB interruption.

| Bench case | Acceptance |
|---|---|
| Default or accessory attach, either orientation, including legacy A-to-C | VBUS_SW remains OFF, always-on draw within available default budget |
| 1.5 A and 3 A data-capable Type-C attach, both orientations | Only fresh valid Attached.SNK enables; measured steady and transient VBUS draw within advertised limit |
| 1.5 A -> default and 3 A -> default, without unplugging and while capturing | Gate turns OFF or measured draw falls within reduced permitted limit within verified required response time; record CC, VBUS, current, PA4, VBUS_SW, data continuity |
| 3 A -> 1.5 A and subsequent upgrade | No overcurrent; full-power qualification re-established only with refreshed state |
| I2C timeout/NACK/stale status, reset, brownout, watchdog, detach | Gate OFF, no uncontrolled re-enable/backfeed |
| Periodic refresh while capturing | Record USB enumerate/disconnect behavior, dropped data/trigger state and recovery; no silent corrupted records |
| VBUS droop, inrush, current limit, thermal and suspend tests | Validate against exact source/current specs and actual board before any full-power or continuous-capture claim |

No physical board is available; none of these tests have been executed. The existing RTL capture-ring reference is not the supervisor firmware. Keep this gate in the next B3/other routing package and release report.
