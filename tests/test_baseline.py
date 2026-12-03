import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import baseline

class BaselineTests(unittest.TestCase):
    def test_expected_ips(self):
        self.assertEqual(baseline.encode_ips([(0x0b9438, b'\x28')]), bytes.fromhex('50415443480b9438000128454f46'))
    def test_apply_rejects_truncated_or_out_of_range(self):
        for patch in (b'PATCH\x00', b'PATCH\x00\x00\x10\x00\x01\x28EOF'):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                baseline.apply_ips(b'abc', patch)
    def test_validate_rejects_wrong_rom(self):
        with self.assertRaises(ValueError):
            baseline.validate_rom(b'wrong')
    def test_patch_application(self):
        self.assertEqual(baseline.apply_ips(b'abc', baseline.encode_ips([(1, b'Z')])), b'aZc')

if __name__ == '__main__':
    unittest.main()
