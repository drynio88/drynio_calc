# DRYNIO_CALC

Modular desktop engineering toolkit — v0.0.6.

## Run

Python 3.12+ with Tkinter (on Debian/Ubuntu install python3-tk).

```sh
python -m drynio_calc
python -m unittest discover -s tests -v
```

Install CCTV storage, PoE, bandwidth and DORI calculators from the in-app repository. Installed calculators work offline.

Modules use validated JSON definitions, SHA-256 integrity checks, bounded arithmetic and automatic interrupted-update recovery. Legacy packages remain supported. Publisher signatures and guaranteed power-loss durability are not implemented.

See [package documentation](docs/PACKAGES.md) and [roadmap](docs/ROADMAP.md).
