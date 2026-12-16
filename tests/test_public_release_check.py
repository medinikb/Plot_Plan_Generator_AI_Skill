import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from public_release_check import scan

class PublicReleaseTests(unittest.TestCase):
    def test_clean_text(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / 'README.md').write_text('Synthetic engineering example.')
            self.assertEqual(scan(td)['status'], 'NO_MATCHES')
    def test_external_identifier(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / 'model.json').write_text('fictional-private-marker')
            self.assertEqual(scan(td, ('fictional-private-marker',))['findings'][0]['kind'], 'external_identifier_match')
    def test_unexpected_attachment(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / 'document.pdf').touch()
            self.assertEqual(scan(td)['findings'][0]['kind'], 'unexpected_file_type')
