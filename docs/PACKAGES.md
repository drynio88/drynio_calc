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

Install and remove operations share an atomic .mutation-lock directory.
After abrupt termination, close all application instances before inspecting
the module directory (~/.drynio_calc/modules). A stale empty lock may then be
removed manually. If .recovery-<id> exists, preserve it until the installed
module has been verified; if the target is missing, restore the backup by
renaming it to <id>. Do not delete the backup blindly. Hidden .stage-* folders
may remain after a crash. Automatic crash recovery is not implemented.
