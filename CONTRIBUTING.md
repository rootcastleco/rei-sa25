# Contributing to Rootcastle REI-SA25

Thank you for your interest in contributing to **REI-SA25**, an open-source 6-layer mixed-signal bench instrument by **[Rootcastle](https://rootcastle.com)** & **[Batuhan Ayribas](https://batuhanayribas.com)**!

Whether you are a high-speed PCB layout engineer, analog front-end designer, FPGA RTL developer, embedded firmware engineer, or mechanical CAD designer, your contributions directly move REI-SA25 toward `v1.0` silicon!

---

## High-Impact Open Engineering Milestones

1. **Final 6-Layer Routing & 0-DRC Sign-Off (`Rev B5R → B6`)**
   - Route `pcb/REI-SA25_B5_placement-fixed.kicad_pcb` keeping `In1.Cu` and `In4.Cu` unbroken GND reference planes, via-in-pad disabled, strict `0.13 mm` clearance / `0.15 mm` min track width, and length-matched `90 Ω` `USB_HS` + `100 Ω` `SAMPLE_XO` differential pairs.
   - Attach an unmodified KiCad 10 `kicad-cli pcb drc --format json` report showing **0 violations and 0 unconnected items**.
2. **USB-C Power Supervisor Firmware (`ATtiny1604` + `TUSB320`)**
   - Implement and unit-test the fail-closed I²C state machine specified in [`evidence/USB_C_POWER_RELEASE_GATE.md`](evidence/USB_C_POWER_RELEASE_GATE.md), or propose a Rev C schematic PR migrating to a continuous dynamic-current CC controller.
3. **ECP5-25F Gateware (`Yosys` / `nextpnr-ecp5`)**
   - Open-source Verilog/nMigen/Amaranth RTL for dual-channel 100 MSPS ADS4225 capture, triggering, EBR ring buffer, ADS1220 DMM SPI master, relay control registers, and 60 MHz FT245 Synchronous FIFO streaming.
4. **OEM 3D CAD & CNC/3D-Printed Bench Enclosure**
   - Replace parametric STEP envelopes in `pcb/component-models/` with exact manufacturer STEP models and design a shielded aluminum or ESD-safe 3D-printed bench enclosure utilizing the 4× M3 mounting holes at `(±85 mm, ±45 mm)`.
5. **Analog Front-End SPICE / Bandwidth Simulation**
   - Share LTspice / ngspice simulations of the `ADA4817-1` + `THS4541` + `909k/101k` compensated divider chain (AC flatness, pulse response, noise floor).

---

## Engineering Ground Rules

- **Never relax or disable DRC rules** to hide clearance, annular ring, or hole-clearance findings. Fix the physical geometry instead (see `evidence/usb-pad-corner-fix.py` for an example).
- **Keep `tscircuit` source (`placement-source/`) and KiCad outputs (`pcb/`) traceable**: document coordinate/net changes clearly in your PR description.
- **Attach independent verification evidence**: include DRC JSON outputs, simulation plots, or bench scope captures in your Pull Request.

---

## Pull Request Workflow

1. Fork [`rootcastleco/rei-sa25`](https://github.com/rootcastleco/rei-sa25) and create a descriptive branch (`feat/b5r-routing`, `rtl/ecp5-capture-ring`, `fw/attiny1604-supervisor`).
2. Keep commits clean and scoped.
3. Open a Pull Request using our PR template with verification logs attached.
