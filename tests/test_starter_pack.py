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


class MultiPackTests(unittest.TestCase):
    REPO = Path(__file__).resolve().parent.parent

    def test_real_packs_and_catalog_have_no_missing_or_conflicting_autoload_ids(self):
        packs_cfg = mirror.load_packs_config(str(self.REPO / 'packs.json'))
        catalog = mirror.load_catalog() if (Path.cwd() / 'payloads_v2.json').exists() else None
        if catalog is None:
            import json
            catalog = json.loads((self.REPO / 'payloads_v2.json').read_text(encoding='utf-8'))['payloads']
        by_id = {p['id']: p for p in catalog}
        conflict_groups = packs_cfg['conflict_groups']

        for pk in packs_cfg['packs']:
            for pid in pk['payload_ids']:
                self.assertIn(pid, by_id, f"Missing {pid} in payloads_v2.json")
            active = {a['id'] for a in pk['autoload']}
            for aid in active:
                self.assertIn(aid, pk['payload_ids'], f"Autoload {aid} missing from {pk['id']}")
            for group in conflict_groups:
                overlap = active & set(group['ids'])
                self.assertLessEqual(len(overlap), 1, f"Conflict in pack {pk['id']}: {overlap}")

    def test_build_all_packs_generates_both_standalone_and_autoloader_zips(self):
        import json
        packs_cfg = json.loads((self.REPO / 'packs.json').read_text(encoding='utf-8'))
        catalog = json.loads((self.REPO / 'payloads_v2.json').read_text(encoding='utf-8'))['payloads']

        with tempfile.TemporaryDirectory() as tmp:
            prev = Path.cwd()
            os.chdir(tmp)
            try:
                Path('payloads').mkdir()
                fake_catalog = []
                for p in catalog:
                    raw = ('fixture-' + p['id']).encode()
                    fname = p['filename']
                    Path('payloads', fname).write_bytes(raw)
                    copy = dict(p)
                    copy['checksum'] = hashlib.sha256(raw).hexdigest()
                    fake_catalog.append(copy)
                packs_file = Path('packs.json')
                packs_file.write_text(json.dumps(packs_cfg), encoding='utf-8')

                mirror.build_all_packs(fake_catalog, str(packs_file))

                for pk in packs_cfg['packs']:
                    st_zip = Path('payloads', pk['standalone_zip'])
                    self.assertTrue(st_zip.is_file())
                    with zipfile.ZipFile(st_zip) as zf:
                        self.assertEqual(len(zf.namelist()), len(pk['payload_ids']))
                        self.assertFalse(any('/' in n for n in zf.namelist()))
                    if pk['autoloader_zip']:
                        al_zip = Path('payloads', pk['autoloader_zip'])
                        self.assertTrue(al_zip.is_file())
                        with zipfile.ZipFile(al_zip) as zf:
                            self.assertEqual(len(zf.namelist()), len(pk['payload_ids']) + 1)
                            cfg = zf.read('nexus_autoloader/autoload.txt').decode()
                            self.assertIn('# PS5 Nexus ', cfg)
            finally:
                os.chdir(prev)

if __name__ == '__main__':
    unittest.main()
