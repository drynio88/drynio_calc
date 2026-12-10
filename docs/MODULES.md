# Local module contract

Modules are discovered in ~/.drynio_calc/modules/<id>/manifest.json.
Required string fields: id, name, version (X.Y.Z), category, description.
Folder name must equal id. IDs use lowercase ASCII letters, digits and underscores, starting with a letter.
Version 0.0.2 discovers metadata only; no external Python is imported or executed.
