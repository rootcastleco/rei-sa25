# Electrical Safety & Security Policy — Rootcastle REI-SA25

## Electrical Safety Notice (Mandatory Reading)

**REI-SA25 is strictly a LOW-VOLTAGE, COMMON-USB-GROUND engineering bench instrument.**

- **NO Galvanic Isolation**: All BNC grounds (`JA`, `JB`), Logic Analyzer ground pins (`JLOGIC`), DMM `COM` (`JCOM`), and the USB-C shield/ground share a **common ground** with the host computer.
- **NO Mains / NO CAT Rating**: Never connect REI-SA25 to AC mains, power-line circuits, unisolated power supplies, or high-energy batteries. Connecting `COM` or BNC ground to a non-ground-referenced potential will create a short circuit through your host PC's USB port.
- **DMM Current Limit**: The `mA` input path is protected by a candidate 125 mA 1206 fuse (`F1`, rated for low-voltage bench measurements ≤ 100 mA only).
- **Pre-Production Prototype Status**: Do not fabricate or energize Rev B2 or unrouted Rev B5R prototypes until all open DRC, power supervisor, and safety gates documented in [`docs/DRC_AND_ROUTING_ANALYSIS.md`](docs/DRC_AND_ROUTING_ANALYSIS.md) and [`docs/POWER_TREE_AND_USB_C.md`](docs/POWER_TREE_AND_USB_C.md) are closed.

---

## Reporting Safety or Security Issues

If you discover a hardware safety hazard (creepage/clearance deficiency, clamping flaw, backfeed path, fuse rating mismatch) or a firmware/host-software security vulnerability:

- Open a GitHub Security Advisory on [`rootcastleco/rei-sa25`](https://github.com/rootcastleco/rei-sa25/security/advisories), or
- Contact **Rootcastle Engineering & Innovation** via [rootcastle.com](https://rootcastle.com) / [batuhanayribas.com](https://batuhanayribas.com).
