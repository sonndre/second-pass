def select_titles(projects, limit=None):
    """Return published titles, newest first. None leaves the selection uncapped."""
    published = [project for project in projects if project["published"]]
    published.sort(key=lambda project: project["day"], reverse=True)
    count = limit or len(published)
    return [project["title"] for project in published[:count]]
