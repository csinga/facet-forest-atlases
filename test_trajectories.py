import json
from pathlib import Path
import unittest

import trajectories as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_incomplete_row(self):
        self.sample["y2005"][0].pop()
        with self.assertRaises(ValueError):
            model.analyze(self.sample)

    def test_recovery(self):
        r = model.analyze(self.sample)
        self.assertEqual(r["DRC"]["trajectories_ha"]["101"],0.09)
        self.assertEqual(r["DRC"]["net_change_ha"],0)
        self.assertEqual(r["Congo"]["omitted_ha"],0.09)


if __name__ == "__main__":
    unittest.main()
