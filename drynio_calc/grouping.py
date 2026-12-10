def group_entries(entries, query=""):
    groups = {}
    query = query.strip().casefold()
    for entry in entries:
        module = entry[0]
        if query not in " ".join((module.name, module.category, module.description, module.id)).casefold():
            continue
        groups.setdefault(module.category, []).append(entry)
    return [(category, sorted(items, key=lambda e: (e[0].name.casefold(), e[0].id)))
            for category, items in sorted(groups.items(), key=lambda pair: pair[0].casefold())]
