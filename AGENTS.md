# AGENTS.md — DRYNIO_CALC

Read README.md, ROADMAP.md and linked docs first. Treat these notes as repository guidance, not a substitute for inspecting current code and tests. Verify the current branch and unmerged work before edits. Keep changes small, explain tradeoffs and tests, and wait for approval before merging or releasing. Do not commit credentials, local personal data or production files.

## Development status

Development is paused indefinitely; retain the repository and existing releases. There is no commitment to further releases or new calculators. Only resume work on an explicit request; review the current repository and existing PRs before any changes.

## Project rules

- Python 3.12+, Tkinter/ttk desktop, terminal-inspired UI; keep native Windows/Linux and portable workflow. Use declarative calculators, not downloaded executable Python; installed calculators work offline.
- Module contracts: drynio_calc/definitions.py, expressions.py, modules.py, installer.py, repository.py, scripts/*_definitions.py, docs/PACKAGES.md. Preserve JSON validation, expression restrictions, bounded ZIP extraction, metadata and digest verification against the trusted catalog.
- catalog-v2 is preferred; catalog.json remains frozen for legacy clients. Never overwrite published ZIP or release; increment module version and verify SHA-256. Do not equate catalog checks with independent digital signatures.
- Preserve OS-owned .mutation-lock and validated recovery/rollback; do not delete recovery artifacts while running. Keep usability features (installed-state indication, double-click opening, informative labels). English naming is a pending normalization, not yet uniformly present on main.
- Keep formulas explicit, units unambiguous and assumptions documented. Verify each new definition with reference cases, invalid inputs and edge cases; packaging estimators are estimates and not production guarantees.
- Run python -m unittest discover -s tests -v and python -m compileall -q drynio_calc. Check desktop builds and actual native GUI separately; do not publish packages or catalogs without review.
