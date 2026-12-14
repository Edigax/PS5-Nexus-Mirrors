import hashlib
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile
import update_payloads as mirror

class StarterPackTests(unittest.TestCase):
    def setUp(self):
        self.previous = Path.cwd()
        self.tmp = tempfile.TemporaryDirectory()
        os.chdir(self.tmp.name)
        Path('payloads').mkdir()
        self.entries = []
        for pid in mirror.PACK_CORE_IDS:
            data = ('fixture-' + pid).encode()
            filename = pid + '.elf'
            Path('payloads', filename).write_bytes(data)
            self.entries.append(dict(id=pid, filename=filename,
                                     checksum=hashlib.sha256(data).hexdigest()))
    def tearDown(self):
        os.chdir(self.previous)
        self.tmp.cleanup()
    def test_complete_pack_and_existing_autoload_behavior(self):
        mirror.build_nexus_pack(self.entries)
        with zipfile.ZipFile(Path('payloads', mirror.PACK_NAME)) as z:
            self.assertEqual(len(z.namelist()), len(mirror.PACK_CORE_IDS) + 1)
            config = z.read('nexus_autoloader/autoload.txt').decode()
            self.assertIn('\nkstuff-ng.elf\n!1000\n', config)
            self.assertIn('# websrv.elf', config)
    def test_unchanged_missing_assets_are_downloaded(self):
        entry = self.entries[0]
        target = Path('payloads', entry['filename'])
        data = target.read_bytes()
        target.unlink()
        def download(url, filename):
            self.assertEqual(url, mirror.BASE_URL + '/' + filename)
            Path('payloads', filename).write_bytes(data)
            return True
        with patch.object(mirror, 'download_file', side_effect=download) as get:
            mirror.build_nexus_pack(self.entries)
            get.assert_called_once()
    def test_missing_catalog_entry_preserves_previous_pack(self):
        output = Path('payloads', mirror.PACK_NAME)
        output.write_bytes(b'previous working pack')
        with self.assertRaises(ValueError):
            mirror.build_nexus_pack(self.entries[:-1])
        self.assertEqual(output.read_bytes(), b'previous working pack')
    def test_bad_hash_is_rejected(self):
        Path('payloads', self.entries[0]['filename']).write_bytes(b'wrong')
        with self.assertRaises(ValueError):
            mirror.build_nexus_pack(self.entries)
        self.assertFalse(Path('payloads', mirror.PACK_NAME).exists())
    def test_missing_hash_is_rejected(self):
        self.entries[0].pop('checksum')
        with self.assertRaises(ValueError):
            mirror.build_nexus_pack(self.entries)
    def test_failed_download_does_not_publish(self):
        Path('payloads', self.entries[0]['filename']).unlink()
        with patch.object(mirror, 'download_file', return_value=False):
            with self.assertRaises(RuntimeError):
                mirror.build_nexus_pack(self.entries)
        self.assertFalse(Path('payloads', mirror.PACK_NAME).exists())
    def test_unsafe_filename_is_rejected(self):
        self.entries[0]['filename'] = '../outside.elf'
        with self.assertRaises(ValueError):
            mirror.build_nexus_pack(self.entries)
    def test_failed_zip_write_preserves_previous_pack(self):
        output = Path('payloads', mirror.PACK_NAME)
        output.write_bytes(b'previous')
        with patch.object(zipfile.ZipFile, 'write', side_effect=OSError('disk full')):
            with self.assertRaises(OSError):
                mirror.build_nexus_pack(self.entries)
        self.assertEqual(output.read_bytes(), b'previous')
        self.assertFalse(Path(str(output) + '.part').exists())
    def test_failed_download_preserves_existing_file(self):
        entry = self.entries[0]
        target = Path('payloads', entry['filename'])
        before = target.read_bytes()
        with patch.object(mirror.urllib.request, 'urlopen', side_effect=OSError('offline')):
            self.assertFalse(mirror.download_file('https://example.invalid/file', entry['filename']))
        self.assertEqual(target.read_bytes(), before)
        self.assertFalse(Path(str(target) + '.part').exists())
    def test_invalid_payload_filter_is_rejected(self):
        Path('payloads.json').write_text('[]')
        with patch.object(mirror, 'load_catalog', return_value=[]):
            with self.assertRaises(ValueError):
                mirror.update_payloads('not-a-payload')

if __name__ == '__main__':
    unittest.main()
