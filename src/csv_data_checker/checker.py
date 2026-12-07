def find_missing_fields(row: dict[str, str]) -> list[str]:
    found = []
    for key, value in row.items():
        if not value.strip():
            found.append(key)
    return found
