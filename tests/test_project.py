import re
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build import read_version


class VersionTests(unittest.TestCase):
    def test_version_is_release_tag_compatible(self):
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertRegex(version, re.compile(r"\A\d+\.\d+(?:\.\d+)?\Z"))

    def test_beta_build_version_is_accepted(self):
        with patch.dict("os.environ", {"GETS_BUILD_VERSION": "0.8-beta.feat-example.42"}):
            self.assertEqual(read_version(), "0.8-beta.feat-example.42")

    def test_nml_compiler_is_available(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "nmlc"), "--version"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertTrue(result.stdout.startswith("0.9.0"), result.stdout)


class DvtCoverageTests(unittest.TestCase):
    def test_legacy_dvt_locomotives_follow_wagon_speed_option(self):
        expected_limits = {
            "DOBUE_DVT_LOCO.pnml": 90,
            "YL_DVT_LOCO.pnml": 120,
            "HASENKASTEN_LOCO.pnml": 120,
            "DOSTO_1GEN_DVT_LOCO.pnml": 140,
            "KARLSRUHER_LOCO.pnml": 140,
            "Modus_DVT_LOCO.pnml": 160,
            "DOSTO_2GEN_DVT_LOCO.pnml": 160,
            "IC2_DVT_LOCO.pnml": 160,
            "X_Wagen_DVT_LOCO.pnml": 140,
        }
        passenger = ROOT / "src" / "PASSENGER"
        for filename, limit in expected_limits.items():
            with self.subTest(filename=filename):
                source = (passenger / filename).read_text(encoding="utf-8")
                self.assertIn(f"wagon_speed_limits ? {limit} : 999", source)
                self.assertIn("version_openttd(16, 0)", source)
                self.assertIn("disable_item(FEAT_TRAINS", source)

    def test_bc6s_becomes_an_unpowered_cab_wagon_in_openttd_16(self):
        source = (ROOT / "src" / "PASSENGER" / "BC6S.pnml").read_text(encoding="utf-8")
        self.assertEqual(source.count("? 0 : 1) hp"), 4)
        self.assertEqual(source.count("? 4 : 0)"), 4)

    def test_dvt_wagon_families_have_hascab(self):
        expected = {
            "DOBUE_DVT.pnml": 2,
            "YL_DVT.pnml": 4,
            "HASENKASTEN.pnml": 8,
            "DOSTO_1GEN_DVT.pnml": 4,
            "KARLSRUHER.pnml": 10,
            "Modus_DVT.pnml": 1,
            "DOSTO_2GEN_DVT.pnml": 4,
            "IC2.pnml": 1,
            "X_Wagen_DVT.pnml": 7,
            "NWAGEN_480.pnml": 6,
        }
        passenger = ROOT / "src" / "PASSENGER"
        for filename, count in expected.items():
            with self.subTest(filename=filename):
                source = (passenger / filename).read_text(encoding="utf-8")
                self.assertGreaterEqual(source.count(", 4);"), count)


if __name__ == "__main__":
    unittest.main()
