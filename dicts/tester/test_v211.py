"""Smaksadvarsler (2.11): pronomenstart, tall i versene og ekko-ad-libs, bare i Hoggorm-profilen."""
import importlib.machinery
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
loader = importlib.machinery.SourceFileLoader('rim_bm_v211', str(ROOT / 'rim-bm'))
spec = importlib.util.spec_from_loader(loader.name, loader)
rb = importlib.util.module_from_spec(spec)
sys.modules[loader.name] = rb
loader.exec_module(rb)

ORD = 'jeg du vi de går står bilen døra kaia trappa lyset glasset jakka tre to klokka'.split()


def vers(linjer, navn='[Verse 1]'):
    return navn + '\n' + '\n'.join(linjer) + '\n'


class Smak(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        tmp = Path(cls.tmp.name)
        cls.words = tmp / 'ord.txt'
        cls.words.write_text('\n'.join(ORD) + '\n', encoding='utf-8')
        cls.data = rb.Data(cls.words, tmp / 'uttale', tmp / 'frekvens', False, False, tmp / 'egne')

    def smak(self, text, typ=None):
        f = rb.smak_funn(rb.analyse_text(self.data, text))
        return [x for x in f if typ is None or x['type'] == typ]

    def test_pronoun_starts_over_threshold(self):
        text = vers(['jeg går til bilen'] * 5 + ['står ved døra'] * 3)
        f = self.smak(text, 'pronomen')
        self.assertEqual(len(f), 1)
        self.assertIn('5 av 8', f[0]['melding'])

    def test_pronoun_starts_at_or_under_threshold(self):
        # 4 av 8 er under 60 %; favorittene ligger på høyst 46 % i et vers.
        self.assertFalse(self.smak(vers(['du står på kaia'] * 4 + ['går mot trappa'] * 4), 'pronomen'))

    def test_short_verse_is_not_judged(self):
        self.assertFalse(self.smak(vers(['vi går'] * 7), 'pronomen'))

    def test_hook_is_not_judged(self):
        self.assertFalse(self.smak(vers(['jeg går til bilen'] * 8, '[Chorus]'), 'pronomen'))

    def test_no_number_in_verses(self):
        f = self.smak(vers(['står ved døra'] * 8))
        self.assertEqual([x['type'] for x in f], ['tall'])

    def test_number_word_or_time_counts(self):
        self.assertFalse(self.smak(vers(['står ved døra'] * 7 + ['tre glass på kaia']), 'tall'))
        self.assertFalse(self.smak(vers(['står ved døra'] * 7 + ['klokka slår']), 'tall'))

    def test_number_in_hook_does_not_count(self):
        text = '[Chorus]\nto glass\n' + vers(['står ved døra'] * 8)
        self.assertTrue(self.smak(text, 'tall'))

    def test_echo_adlibs(self):
        ekko = [f'står ved døra (døra)' for _ in range(8)] + ['går mot trappa (yeah)'] * 2
        f = self.smak(vers(ekko), 'ad-libs')
        self.assertEqual(len(f), 1)
        self.assertIn('8 av 10', f[0]['melding'])

    def test_mixed_adlibs_pass(self):
        blandet = ['står ved døra (døra)'] * 4 + ['går mot trappa (yeah)'] * 6
        self.assertFalse(self.smak(vers(blandet), 'ad-libs'))

    def test_echo_matches_word_start(self):
        self.assertTrue(rb._ekko('går mot trappa (trapp, ooh)', 'trappa'))
        self.assertTrue(rb._ekko('Ser du lyset (lyset)', 'lyset'))
        self.assertFalse(rb._ekko('går mot trappa (ey)', 'trappa'))
        self.assertFalse(rb._ekko('går mot trappa', 'trappa'))

    def test_only_hoggorm_profile(self):
        text = vers(['jeg går til bilen (bilen)'] * 10)
        typer = lambda profil: {f['type'] for f in rb.sjekk_tekst(self.data, text, [], profil)}
        self.assertTrue({'pronomen', 'tall', 'ad-libs'} <= typer('hoggorm'))
        for profil in ('sang', 'rap'):
            self.assertFalse({'pronomen', 'tall'} & typer(profil))

    def test_taste_warnings_do_not_stop_gate(self):
        text = vers(['jeg går til bilen (bilen)'] * 10)
        rep = rb.analyse_text(self.data, text)
        funn = rb.sjekk_tekst(self.data, text, [], 'hoggorm', streng=True)
        port = rb.port_tekst(self.data, rep, funn, 'hoggorm')
        self.assertFalse({'pronomen', 'tall', 'ad-libs'} & {f['type'] for f in port['feil']})
        self.assertTrue({'pronomen', 'tall'} <= {f['type'] for f in port['advarsler']})

    def test_cli_shows_taste_warning(self):
        path = Path(self.tmp.name) / 'lat.txt'
        path.write_text(vers(['jeg går til bilen'] * 8), encoding='utf-8')
        out = subprocess.run([sys.executable, str(ROOT / 'rim-bm'), '--wordlist', str(self.words), '--ingen-cache',
                              '--tekst', str(path), '--sjekk', '--profil', 'hoggorm', '--fasit', self.tmp.name],
                             capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn('[pronomen]', out.stdout)
        self.assertIn('[tall]', out.stdout)


if __name__ == '__main__':
    unittest.main()
