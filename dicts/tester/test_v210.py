"""Innholdssjekken (2.10): fyllhaler, rimord med forledd, gjentakelser, omskriving og bilder."""
import importlib.machinery
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
loader = importlib.machinery.SourceFileLoader('rim_bm_v210', str(ROOT / 'rim-bm'))
spec = importlib.util.spec_from_loader(loader.name, loader)
rb = importlib.util.module_from_spec(spec)
sys.modules[loader.name] = rb
loader.exec_module(rb)

# Substantiv med flertall (-ene) teller som bilder; resten er rim- og fyllord.
SUBST = 'bord stol glass lapp jakk lomm kai båt sol'.split()
ORD = [f for s in SUBST for f in (s, s + 'en', s + 'et', s + 'a', s + 'ene')] + \
    'ordet bordet talt betalt topp stopp stresset gjort bort fall tall kald sluttet vinduet tror slutt ' \
    'kjenner ser vet tenker føler alltid aldri drømmer tiden sjelen håpet'.split()


class Innhold(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        tmp = Path(cls.tmp.name)
        cls.words = tmp / 'ord.txt'
        cls.words.write_text('\n'.join(ORD) + '\n', encoding='utf-8')
        cls.data = rb.Data(cls.words, tmp / 'uttale', tmp / 'frekvens', False, False, tmp / 'egne')

    def funn(self, text, typ=None):
        rep = rb.analyse_text(self.data, text)
        f = rb.innhold_funn(self.data, rep)
        return [x for x in f if typ is None or x['type'] == typ]

    def port(self, text, profil='rap'):
        rep = rb.analyse_text(self.data, text)
        funn = rb.sjekk_tekst(self.data, text, [], profil, streng=True)
        return rb.port_tekst(self.data, rep, funn, profil)

    def test_tail_with_filler_word_stops(self):
        f = self.funn('[Verse 1]\nHu holder blikket, jeg holder glasset\nOg natta tar oss, det er ikke stresset\n', 'fyll')
        self.assertEqual(len(f), 1)
        self.assertIn('det er ikke stresset', f[0]['melding'])
        self.assertEqual(f[0]['linje'], 2)

    def test_plain_tail_is_only_a_warning(self):
        text = '[Verse 1]\nVi sto i båten\nog det var kald\n'
        self.assertFalse(self.funn(text, 'fyll'))
        self.assertTrue(self.funn(text, 'hale'))

    def test_tail_outside_verse_is_ignored(self):
        self.assertFalse(self.funn('[Chorus]\nVi ler av lappen\nden ligger der den er satt\n'))

    def test_prefixed_rhyme_word(self):
        f = self.funn('[Verse 1]\nJeg har talt\nalt er betalt\n', 'rimord')
        self.assertEqual(len(f), 1)
        self.assertIn('forledd', f[0]['melding'])

    def test_new_onset_is_a_real_rhyme(self):
        self.assertFalse(self.funn('[Verse 1]\nvi går til topp\nså sier hun stopp\n', 'rimord'))

    def test_rhyme_word_repeated_inside_line(self):
        f = self.funn('[Verse 1]\nHu legger ett nytt ord på bordet\nOg ingen ved bordet tar ordet\n', 'rimord')
        self.assertEqual(len(f), 1)
        self.assertIn('står igjen inne i linja', f[0]['melding'])

    def test_same_stem_three_times_in_verse(self):
        text = '[Verse 1]\nlappen i jakka\nlappen på bordet\nlappene på stolen\n'
        f = self.funn(text, 'gjentatt')
        self.assertEqual(len(f), 1)
        self.assertIn('×3', f[0]['melding'])
        self.assertFalse(self.funn(text.replace('[Verse 1]', '[Chorus]'), 'gjentatt'))

    def test_pronouns_do_not_count_as_repetition(self):
        self.assertFalse(self.funn('[Verse 1]\ndere i båten\ndere på kaia\ndere ved bordet\n', 'gjentatt'))

    def test_restated_phrase_and_shared_image(self):
        f = self.funn('[Verse 1]\nJeg talte feil, og det er gjort\nDet er gjort, og arket er bort\n', 'omskriving')
        self.assertEqual(len(f), 1)
        self.assertIn('det er gjort', f[0]['melding'])
        g = self.funn('[Verse 1]\nglasset står på bordet\nbordet og glasset\n', 'likt bilde')
        self.assertEqual(len(g), 1)

    def test_abstract_long_verse_stops_short_verse_warns(self):
        abstrakt = ['jeg tror på håpet', 'jeg kjenner tiden', 'jeg føler sjelen', 'jeg tenker alltid',
                    'jeg ser drømmer', 'jeg vet det aldri', 'lappen i jakka', 'glasset på bordet']
        f = self.funn('[Verse 1]\n' + '\n'.join(abstrakt) + '\n')
        self.assertEqual([x['type'] for x in f if x['type'] in ('bilder', 'abstrakt')], ['bilder'])
        self.assertIn('2 av 8', [x for x in f if x['type'] == 'bilder'][0]['melding'])
        kort = self.funn('[Verse 1]\n' + '\n'.join(abstrakt[:4]) + '\n')
        self.assertEqual([x['type'] for x in kort if x['type'] in ('bilder', 'abstrakt')], ['abstrakt'])

    def test_concrete_words(self):
        self.assertEqual(rb._bilder(self.data, ['lappen', 'i', 'jakka']), ['lappen', 'jakka'])
        self.assertEqual(rb._bilder(self.data, ['jeg', 'tror', 'på', 'håpet']), [])
        self.assertEqual(rb._bilder(self.data, ['hvert', 'glass', 'på', 'Havna']), ['glass', 'Havna'])
        self.assertEqual(rb._bilder(self.data, ['stillhet', 'og', 'kjærlighet']), [])

    def test_stem(self):
        self.assertEqual(rb._stamme('lappen'), rb._stamme('lappene'))
        self.assertEqual(rb._stamme('lomma'), rb._stamme('lommen'))
        self.assertEqual(rb._stamme('glasset'), rb._stamme('glass'))

    def test_port_gate_and_summary(self):
        god = '[Verse 1]\nlappen i jakka\nlappen i jakka\nglasset er bort\nhan har gjort\n'
        p = self.port(god)
        self.assertNotIn('fyll', [f['type'] for f in p['feil']])
        self.assertEqual((p['bildelinjer'], p['verslinjer']), (3, 4))
        darlig = '[Verse 1]\nlappen i jakka\nglasset står på bordet\nhan har gjort\nog det er bare gjort\n'
        p = self.port(darlig)
        self.assertFalse(p['godkjent'])
        self.assertIn('fyll', [f['type'] for f in p['feil']])
        self.assertIn('gjentatt', [f['type'] for f in self.port(
            '[Verse 1]\nlappen i jakka\nlappen på bordet\nlappene på stolen\nglasset er bort\n')['advarsler']])

    def test_cli_prints_image_share(self):
        with tempfile.TemporaryDirectory() as d:
            fil = Path(d) / 'lat.txt'
            fil.write_text('[Verse 1]\nlappen i jakka\nglasset står på bordet\nhan har gjort\n'
                           'og det er ikke gjort\n', encoding='utf-8')
            base = [sys.executable, str(ROOT / 'rim-bm'), '--wordlist', str(self.words), '--uttale',
                    str(Path(d) / 'u'), '--frekvens', str(Path(d) / 'f'), '--egne', str(Path(d) / 'e'),
                    '--ingen-cache']
            r = subprocess.run(base + ['--tekst', str(fil), '--sjekk', '--streng', '--profil', 'rap'],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stderr)
            self.assertIn('bilder 2/4 verslinjer', r.stdout)
            self.assertIn('[fyll]', r.stdout)


if __name__ == '__main__':
    unittest.main()
