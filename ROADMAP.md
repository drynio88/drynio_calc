# Project status and roadmap

Baseline reviewed 2026-12-30: `main` at `f5997f80ba47fc90663a8e6b18379a89001d3e75`. Based on tracked source, existing documentation and open PR metadata, not on a new test execution or production inspection. Existing [release plan](docs/ROADMAP.md) is retained. Pending work is not a promise of implementation.

## Status: paused

No planned feature development or release is committed. Keep the existing code, catalog and history available; revisit only if a concrete need arises. The backlog below is preserved as reference, not a 2027 schedule.

## Verified snapshot on main
- Version 0.0.6; published catalog-v2 has eight entries: cctv_storage, poe, bandwidth, dori (1.1.0 each); file_transfer, energy_cost, ups_runtime, ohms_law (1.0.0 each).
- Installer, offline modules, declarative engine, integrity and recovery tests present; CI tests Linux/Windows and builds native artifacts. No claim that all planned calculators are published or that the native smoke tests have passed.
- Open PRs at review: #18 release/v0.0.6, #26 English labels, #27 packaging calculator roadmap, #28 Board Weight & Area targeting feature/english-interface. Inspect their base and changes before merging; do not assume the dependent PR targets main.

## Next work (only when development resumes)
- [ ] Compare open PRs with refreshed main, particularly #26–28 dependency and duplicate release branch.
- [ ] Native GUI smoke tests, standalone binaries and packaging release gates; verify catalog against release artifacts, retain existing versioning contract.
- [ ] Networking/storage: Subnet/CIDR, RAID/RAIDZ, VRAM and other entries in docs/ROADMAP.md, verify what is implemented versus published before planning.
- [ ] Packaging extensions: FEFCO Blank Size, Board Weight & Area, Palletization, Flat Pack Palletization, BCT Estimator. Require validated formulas, units and assumptions; no unsupported engineering guarantees.
- [ ] Integrated CCTV project calculator reusing existing storage/bandwidth/PoE/DORI/energy modules.
- [ ] Stabilization and documentation before feature expansion.
