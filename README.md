# DRYNIO_CALC

Modular Engineering Toolkit — v0.0.6 (development preview).

## Run

Python 3.12+ with Tkinter (on Debian/Ubuntu install python3-tk).

```sh
python -m drynio_calc
python -m unittest discover -s tests -v
```

Install calculators from Repozytorium; installed calculators work offline.
Available: CCTV storage, PoE, bandwidth and DORI.
Downloaded modules contain declarative JSON, not executable Python.
Packages are checked against SHA-256 from the trusted catalog.

See [package documentation](docs/PACKAGES.md) and [roadmap](docs/ROADMAP.md).
Automatic process-interruption recovery is supported; power-loss durability
is not guaranteed. Native GUI smoke testing and standalone binaries remain
release tasks.

### Catalog and project status

The checked-in catalog-v2.json is the authoritative list of published module entries at this revision. It contains eight entries: CCTV Storage, PoE, bandwidth, DORI, File Transfer Time, Energy Cost, UPS Runtime and Ohm's Law. The backlog and open work are described in [ROADMAP.md](ROADMAP.md). Existing long-term plans are retained in [docs/ROADMAP.md](docs/ROADMAP.md).

## Continuation

See [AGENTS.md](AGENTS.md) for development rules and [ROADMAP.md](ROADMAP.md) for the verified baseline and pending work.
