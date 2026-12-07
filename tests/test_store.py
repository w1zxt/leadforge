import tempfile
import unittest
from pathlib import Path
from leadforge.store import Store, domain


class StoreTests(unittest.TestCase):
    def test_import_status(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'data.csv'
            path.write_text('name,website\nA,example.com\nB,www.example.com\n')
            s = Store(':memory:')
            try:
                self.assertEqual(s.import_csv(path), 1)
                s.status('example.com', 'qualified')
                self.assertEqual(len(s.list(status='qualified')), 1)
                self.assertEqual(s.list(query='missing'), [])
            finally:
                s.db.close()

    def test_invalid(self):
        with self.assertRaises(ValueError):
            domain('ftp://example.com')
