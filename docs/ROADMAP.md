# DRYNIO_CALC

Run from the repository root: `python -m drynio_calc`.
Requires Python 3.12+ with Tkinter (on Debian/Ubuntu install python3-tk).
Tests: `python -m unittest discover -s tests -v`.

0.0.1: desktop shell.
0.0.2: local module contract.
0.0.3: trusted GitHub catalog.
0.0.4: install/update/remove with integrity checks and safe extraction required before executing downloaded code.
0.0.5: CCTV storage, PoE, bandwidth, DORI.
0.1.0: tested public release.

## Release gates

- 0.0.6: security review, independent calculator definitions, compatibility and rollback.
- 0.1.0: tested public release, Windows/Linux packaging, system/light/dark appearance.

## Approved calculator backlog (proposed order after 0.1.0)

### 0.2 — Networking and storage
- [ ] Subnet / CIDR: IPv4 and IPv6 network ranges, prefix and address counts.
- [ ] File transfer time: size, throughput, efficiency, explicit decimal/binary units.
- [ ] RAID / RAIDZ: usable capacity and fault tolerance by layout; estimates exclude filesystem overhead unless specified.

### 0.3 — Power and electronics
- [ ] UPS runtime: load, battery energy, efficiency and usable fraction; manufacturer runtime curves take precedence.
- [ ] Electricity cost: power, operating hours, tariff, monthly/yearly consumption.
- [ ] Ohm's law: voltage, current, resistance and power from valid independent inputs.

### 0.4 — Hardware
- [ ] VRAM requirements: model parameters, quantization, KV cache and overhead; estimate only.


### Corrugated Packaging — approved industry pack (release TBD)
- [ ] FEFCO Blank Size: initially 0200, 0201 and 0204; internal dimensions, configurable flute allowances and glue flap, separate net and gross blank dimensions. Validate against approved drawings before production use.
- [ ] Board Weight & Area: sheet dimensions, grammage, quantity, net/gross area and mass; explicit waste assumptions.
- [ ] Palletization: assembled boxes, rectangular layer layouts with rotation, pallet dimensions, height and weight limits; no guarantee of optimal packing.
- [ ] Flat Pack Palletization: actual folded footprint and thickness or measured bundle dimensions, bundle quantity, pallet height and load limits.
- [ ] BCT Estimator: simplified McKee estimate with ECT, board caliper and box perimeter, consistent units and documented applicability; not a substitute for compression testing.

Use English names, fields, descriptions and results. Keep technological allowances configurable rather than assuming a universal factory standard. Confirm FEFCO formulas and palletization assumptions before implementation. Do not duplicate the previously approved palletization and cardboard mass modules.

### 0.5 — Integrated CCTV design
- [ ] Complete CCTV project: camera count, recording, storage, bandwidth, PoE, UPS, energy and indicative cost; reuse existing calculation logic.

Each module requires documented assumptions, input validation, reference calculation tests, versioned packages and offline operation. Release numbers are provisional. Keep Tkinter/ttk and the terminal visual style.
