import unittest
from pathlib import Path

from codec import ROOT, prepare_input


class InputTests(unittest.TestCase):
    def test_practicum(self):
        for i in range(1, 15):
            path = ROOT / "examples" / f"task_1_{i:02}.json"
            with self.subTest(path=path):
                self.assertEqual(prepare_input(path, "010"), "σ010")
                self.assertEqual(prepare_input(path, "σ010"), "σ010")
                self.assertEqual(prepare_input(path, ""), "σ")

    def test_other_machines_keep_literal_input(self):
        for path in (ROOT / "examples/invert.json", ROOT / "examples/task_custom.json",
                     Path("custom/task_1_01.json")):
            for word in ("010", "", "σ010"):
                self.assertEqual(prepare_input(path, word), word)
