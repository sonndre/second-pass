from selection import select_titles


def gallery_titles(projects, settings):
    count = settings.get("max_titles") or 2
    return select_titles(projects, count)


def gallery_heading(room):
    # TODO: agree on room capitalization before the exhibition.
    return "Projects in " + room.strip()
