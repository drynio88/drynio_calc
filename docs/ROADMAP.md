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

### 0.4 — Hardware and packaging
- [ ] VRAM requirements: model parameters, quantization, KV cache and overhead; estimate only.
- [ ] Palletization: rectangular layouts, rotation, stack height and load constraints; no guarantee of optimal packing.
- [ ] Cardboard mass and area: sheet dimensions, grammage, quantity and waste.

### 0.5 — Integrated CCTV design
- [ ] Complete CCTV project: camera count, recording, storage, bandwidth, PoE, UPS, energy and indicative cost; reuse existing calculation logic.

Each module requires documented assumptions, input validation, reference calculation tests, versioned packages and offline operation. Release numbers are provisional. Keep Tkinter/ttk and the terminal visual style.
