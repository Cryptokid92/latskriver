import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class Latduell(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.rot = Path(tmp.name)
        self.filer = []
        for nr in range(3):
            fil = self.rot / f"privat-{nr}.txt"
            fil.write_text(f"[Verse 1]\nÉn\nTo\nTre\nFire {nr}\n[Chorus]\nGå!\nGå!\n",
                           encoding="utf-8")
            self.filer.append(fil)

    def kjør(self, *args, ok=True):
        svar = subprocess.run([sys.executable, Path(__file__).with_name("latduell.py"),
                               self.rot, *args], capture_output=True, text=True)
        self.assertEqual(svar.returncode, 0 if ok else 2, svar.stderr)
        return svar.stdout if ok else svar.stderr

    def test_hele_runden(self):
        visning = self.kjør("blind", *self.filer)
        self.assertNotIn("privat", visning)
        self.assertEqual(visning, self.kjør("vis"))
        self.assertEqual(visning.count("5. Gå!"), 3)
        for i in range(3):
            self.assertEqual(visning.count(f"4. Fire {i}"), 1)
        self.kjør("blind", *self.filer, ok=False)
        self.assertEqual(visning, self.kjør("vis"))
        self.kjør("velg", "B", "1", "4", "5")
        self.kjør("velg", "A", "1", "4", "5", ok=False)
        linjer = json.loads((self.rot / "runde.json").read_text(encoding="utf-8"))["B"]
        tekst = self.rot / "ren.txt"
        tekst.write_text(f"Én\n{linjer[3]}\nGå!\n", encoding="utf-8")
        self.kjør("sjekk", tekst)
        tekst.write_text(f"Én\n{linjer[3]}\nGå\n", encoding="utf-8")
        self.assertIn("Gå!", self.kjør("sjekk", tekst, ok=False))

    def test_ugyldig_valg_låser_ikke_runden(self):
        self.kjør("blind", *self.filer)
        for nr in ("0", "7", "5", "6"):
            self.kjør("velg", "C", "1", "5", nr, ok=False)
        self.kjør("velg", "C", "1", "2", "5")

    def test_duplikat_og_ufullstendig_skisse(self):
        self.kjør("blind", *([self.filer[0]] * 3), ok=False)
        self.filer[0].write_text("[Verse 1]\nKort\n[Chorus]\nGå!", encoding="utf-8")
        self.kjør("blind", *self.filer, ok=False)
        self.assertFalse((self.rot / "runde.json").exists())
