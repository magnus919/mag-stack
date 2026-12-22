import unittest

from validate import check_catalog


class CatalogTests(unittest.TestCase):
    def test_wrong_source(self):
        entry = {"name": "mag-stack", "source": "../outside"}
        with self.assertRaisesRegex(ValueError, "Incorrect plugin source"):
            check_catalog({"name": "mag-stack", "plugins": [entry]}, "./plugins/mag-stack")
