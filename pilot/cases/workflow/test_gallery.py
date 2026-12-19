import unittest

from gallery import gallery_titles
from selection import select_titles


PROJECTS = [
    {"title": "Clock", "day": 2, "published": True},
    {"title": "Draft", "day": 4, "published": False},
    {"title": "Bell", "day": 1, "published": True},
    {"title": "Kite", "day": 3, "published": True},
]


class GalleryTests(unittest.TestCase):
    def test_default_gallery(self):
        self.assertEqual(gallery_titles(PROJECTS, {}), ["Kite", "Clock"])

    def test_uncapped_selection(self):
        self.assertEqual(select_titles(PROJECTS), ["Kite", "Clock", "Bell"])

    def test_single_title(self):
        self.assertEqual(gallery_titles(PROJECTS, {"max_titles": 1}), ["Kite"])
