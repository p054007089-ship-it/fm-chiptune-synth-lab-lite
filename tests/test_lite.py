#!/usr/bin/env python3
"""Automated tests for FM / Chiptune Synth Patch Lab Lite (MIT)."""

from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import fm_lite  # noqa: E402


class TestFmSynthLite(unittest.TestCase):
    def test_six_free_2op_presets_valid(self):
        pdir = ROOT / "presets"
        files = sorted(pdir.glob("*.json"))
        self.assertEqual(len(files), 6)
        for fp in files:
            doc = json.loads(fp.read_text(encoding="utf-8"))
            self.assertIn(doc["algo"], ("2op_serial", "2op_parallel"))
            self.assertEqual(fm_lite.validate_patch(doc), [], fp.name)

    def test_rejects_4op_and_bad_patches(self):
        good = json.loads((ROOT / "presets" / "fm_bass_punch.json").read_text(encoding="utf-8"))
        p4 = dict(good, algo="4op_chain")
        self.assertTrue(fm_lite.validate_patch(p4))
        bad_fmt = dict(good, format="other-1")
        self.assertTrue(fm_lite.validate_patch(bad_fmt))
        bad_wave = json.loads(json.dumps(good))
        bad_wave["ops"][0]["wave"] = "unknown"
        self.assertTrue(fm_lite.validate_patch(bad_wave))
        bad_ratio = json.loads(json.dumps(good))
        bad_ratio["ops"][1]["ratio"] = 0
        self.assertTrue(fm_lite.validate_patch(bad_ratio))

    def test_cli_exit_codes(self):
        self.assertEqual(fm_lite.main(["presets"]), 0)
        self.assertEqual(fm_lite.main(["validate", str(ROOT / "presets" / "coin_ping.json")]), 0)
        with tempfile.TemporaryDirectory() as td:
            bad = Path(td) / "bad.json"
            doc = json.loads((ROOT / "presets" / "coin_ping.json").read_text(encoding="utf-8"))
            doc["algo"] = "4op_chain"
            bad.write_text(json.dumps(doc), encoding="utf-8")
            self.assertEqual(fm_lite.main(["validate", str(bad)]), 1)
            self.assertEqual(fm_lite.main(["validate", str(Path(td) / "missing.json")]), 2)

    def test_lite_stays_lite_no_pro_dsp_leak(self):
        src = (ROOT / "fm_lite.py").read_text(encoding="utf-8")
        for tok in ("def render_loop", "def encode_wav", "def godot_import", "sub_growl_4op", "4op_chain", "4op_dual_pair", "4op_branch"):
            self.assertNotIn(tok, src)

    def test_zero_trademarks_and_cjk(self):
        tm_pat = re.compile(r"\b(?:DX7|YM2612|Yamaha|Sega|Genesis|NES|Game Boy|SID|Bfxr|FamiTracker|Steam|OPL|SNES|PICO-8|Sfxr|Chiptone)\b", re.I)
        for fp in ROOT.rglob("*"):
            if not fp.is_file() or fp.name == "test_lite.py" or "__pycache__" in fp.parts:
                continue
            txt = fp.read_text(encoding="utf-8")
            self.assertIsNone(tm_pat.search(txt), f"trademark in {fp.name}")
            self.assertIsNone(re.search(r"[\u4e00-\u9fff]", txt), f"CJK in {fp.name}")


if __name__ == "__main__":
    unittest.main()
