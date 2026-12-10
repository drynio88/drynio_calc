# Package publishing

Build with `python -m scripts.build_modules` from the repository root.
Catalog entries require lowercase hexadecimal SHA-256. Publish <id>.zip under
release tag <id>-<version>. ZIP root contains manifest.json and optionally
calculator.json (required for new declarative modules). Python code is forbidden.
Metadata must match the catalog. Maximum compressed and expanded size: 4 MiB.
SHA-256 checks integrity against the trusted catalog, not independent signatures.

The original repository/catalog.json remains frozen for legacy clients.
New clients prefer repository/catalog-v2.json, falling back only on HTTP 404.
Never overwrite a published package; increment its module version.

## Recovery

Install, remove and recovery share an OS-owned lock on .mutation-lock.
The lock file persists; do not delete it while any application instance runs.
The operating system releases the lock when the process exits.
Opening installed modules or starting a mutation restores a missing target
from its backup, validates committed targets before deleting backups, and
cleans abandoned staging directories.

Invalid targets and legacy directory locks require manual inspection.
Close all instances before inspecting ~/.drynio_calc/modules.
Preserve recovery backups until their contents have been verified.
This handles interrupted processes, not guaranteed durability after power loss.
