import importlib.util
import shutil
import sys
import tempfile
import unittest
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import studio


class Studio(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.rot = Path(tmp.name)
        self.wav = self.rot / "lyd.wav"

    def test_motiv(self):
        studio.melodi(120, "60 - . 67".split(), self.wav)
        with wave.open(str(self.wav)) as w:
            self.assertEqual(w.getnframes(), 16000)
            w.setpos(8000)
            self.assertFalse(any(w.readframes(4000)))
        with self.assertRaises(FileExistsError):
            studio.melodi(120, ["60"], self.wav)

    def test_ugyldig(self):
        for mønster in ("- 60", ". .", "97", "60 . -"):
            with self.assertRaises(ValueError):
                studio.melodi(120, mønster.split(), self.wav)

    def test_profil(self):
        fil = self.rot / "sang.txt"
        fil.write_text("[Verse 1]\nTo ord\n[Hook]\nGå\n", encoding="utf-8")
        data = dict(studio.tekstdata(fil), bpm_anslag=None, lavt_nivå_pct=5,
                    tonespenn_halvtoner=7, energi_8=[50]*8, notat="Pust")
        for i, bpm in enumerate([90, 100, None, 120]):
            valg = "forkastet" if i == 3 else "favoritt"
            studio.lagre(self.rot / f"{i}.json", dict(data, bpm_anslag=bpm, valg=valg))
        profil = studio.profil(self.rot)
        self.assertEqual(profil["favoritt"]["bpm_anslag"], {"median": 95, "n": 2})
        self.assertEqual(profil["forkastet"]["linjer_før_hook"]["median"], 1)
        with self.assertRaises(FileExistsError):
            studio.lagre(self.rot / "0.json", {})

    @unittest.skipUnless(shutil.which("ffmpeg") and importlib.util.find_spec("numpy"),
                         "Lydanalyse trenger ffmpeg og numpy")
    def test_lyd(self):
        studio.melodi(120, ["60", ".", "67", "."] * 12, self.wav)
        data = studio.analyser(self.wav)
        self.assertEqual(data["sekunder"], 12)
        self.assertEqual(data["tonespenn_halvtoner"], 7)
        self.assertIn(data["bpm_anslag"], [60, 120])
        self.assertAlmostEqual(data["lavt_nivå_pct"], 50, delta=5)
