# Package publishing

Catalog entries require sha256 (lowercase hexadecimal). Publish <id>.zip under release tag <id>-<version>. ZIP root contains manifest.json and optionally calculator.py and view.py. Metadata must match catalog. Maximum compressed and expanded size: 4 MiB. No downloaded code is executed in this version. SHA-256 checks integrity against the trusted catalog, not independent publisher signatures.
