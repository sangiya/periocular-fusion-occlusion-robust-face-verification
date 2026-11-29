"""Reject destinations outside the dataset workspace before creating crops."""
from pathlib import Path
import importlib.util
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('prepare_inputs', ROOT/'tools/prepare_inputs.py')
inputs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(inputs)


class InputPaths(unittest.TestCase):
    def test_paths_cannot_escape_dataset_root(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            for value in ['../file.jpg', '/tmp/file.jpg', r'C:\data\file.jpg',
                          r'work\..\..\file.jpg', 'results/file.jpg', '']:
                with self.subTest(value=value), self.assertRaises(ValueError):
                    inputs.local(root, value)

    def test_windows_and_posix_records_resolve_to_same_input(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            expected = root/'work'/'rmfrd_periocular'/'peri_000000.jpg'
            self.assertEqual(inputs.local(root, 'work/rmfrd_periocular/peri_000000.jpg'), expected)
            self.assertEqual(inputs.local(root, r'work\rmfrd_periocular\peri_000000.jpg'), expected)


if __name__ == '__main__':
    unittest.main()
