"""Rimporten (2.9): --sjekk --streng, {rim AABB}, erstatningsord og flere filer, med en liten ordliste."""
import importlib.machinery
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
loader = importlib.machinery.SourceFileLoader('rim_bm_v29', str(ROOT / 'rim-bm'))
spec = importlib.util.spec_from_loader(loader.name, loader)
rb = importlib.util.module_from_spec(spec)
sys.modules[loader.name] = rb
loader.exec_module(rb)

ORD = 'sol stol pol kald skall fall hus mus brus ut slutt det setet båt'.split()
REN = '[Verse 1]\nJeg ser en sol\nhan sitter på en stol\nlufta er kald\nglasset er fall\n'


class Port(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        tmp = Path(cls.tmp.name)
        cls.words = tmp / 'ord.txt'
        cls.words.write_text('\n'.join(ORD) + '\n', encoding='utf-8')
        cls.data = rb.Data(cls.words, tmp / 'uttale', tmp / 'frekvens', False, False, tmp / 'egne')

    def port(self, text, profil='rap', streng=True):
        rep = rb.analyse_text(self.data, text)
        funn = rb.sjekk_tekst(self.data, text, [], profil, streng=streng)
        return rb.port_tekst(self.data, rep, funn, profil)

    def rimfeil(self, port):
        return [f for f in port['feil'] if f['type'] in ('rim', 'rimmerke')]

    def test_marker_parsing(self):
        self.assertEqual(rb.rim_merke('{rim AABB}'), 'AABB')
        self.assertEqual(rb.rim_merke('{ Rim abxb }'), 'AB-B')
        self.assertEqual(rb.rim_merke('{rim A-A-}'), 'A-A-')
        self.assertIsNone(rb.rim_merke('{rim}'))
        self.assertIsNone(rb.rim_merke('{flow A 10}'))

    def test_rim_marker_is_not_unknown(self):
        rep = rb.analyse_text(self.data, '[Verse 1]\n{rim AA}\nsol\nstol\n')
        self.assertFalse(rep['advarsler'])
        self.assertEqual(rep['seksjoner'][0]['rimblokker'][0]['linjer'], [1, 2])

    def test_clean_verse_passes(self):
        port = self.port(REN)
        self.assertTrue(port['godkjent'], port)
        self.assertEqual((port['rimkrav'], port['rimkrav_oppfylt'], port['rimandel']), (2, 2, 1.0))

    def test_missing_rhyme_fails_with_suggestions(self):
        port = self.port(REN.replace('glasset er fall', 'glasset er hus'))
        feil = self.rimfeil(port)
        self.assertFalse(port['godkjent'])
        self.assertEqual([(f['linje'], f['sluttord'], f['partner']) for f in feil], [(4, 'hus', 'kald')])
        self.assertEqual(sorted(feil[0]['forslag']), ['fall', 'skall'])  # rim på partneren kald, ikke kald selv

    def test_suggestions_skip_used_words(self):
        port = self.port('[Verse 1]\nen sol\nen hus\nen stol\nen båt\n')
        forslag = {f['sluttord']: f['forslag'] for f in self.rimfeil(port)}
        self.assertNotIn('stol', forslag['båt'])
        self.assertIn('pol', forslag['båt'])

    def test_abcb_default(self):
        port = self.port('[Verse 1]\nen båt\nen sol\nen hus\nen stol\n')
        self.assertTrue(port['godkjent'], port['feil'])

    def test_marker_scheme_repeats(self):
        tekst = '[Verse 1]\n{rim AABB}\n' + '\n'.join(['sol', 'stol', 'kald', 'skall', 'hus', 'mus', 'ut', 'båt'])
        port = self.port(tekst)
        self.assertEqual([f['linje'] for f in self.rimfeil(port)], [8])
        self.assertEqual(port['rimkrav'], 4)

    def test_marker_free_lines_and_hook(self):
        tekst = '[Chorus]\n{rim A-A-}\nsol\nbåt\nstol\nhus\n'
        port = self.port(tekst)
        self.assertTrue(port['godkjent'], port['feil'])
        self.assertEqual(port['rimkrav'], 1)

    def test_hook_without_marker_has_no_requirement(self):
        self.assertEqual(self.port('[Chorus]\nsol\nbåt\n')['rimkrav'], 0)

    def test_single_letter_in_marker_is_an_error(self):
        port = self.port('[Verse 1]\n{rim ABB}\nsol\nkald\nskall\n')
        self.assertEqual([f['type'] for f in port['feil']], ['rimmerke'])

    def test_same_word_fails(self):
        port = self.port('[Verse 1]\n{rim AA}\nen sol\nto sol\n')
        self.assertIn('samme ord', self.rimfeil(port)[0]['melding'])

    def test_weak_end_word_fails(self):
        port = self.port('[Verse 1]\n{rim AA}\nhan sitter på setet\nalle skal vite det\n')
        self.assertIn('trykklett', self.rimfeil(port)[0]['melding'])

    def test_skew_rhyme_profile(self):
        tekst = '[Verse 1]\n{rim AA}\nhan går ut\nfor det er slutt\n'
        self.assertEqual(rb.skjevt_key(self.data.info('ut').nokkel), rb.skjevt_key(self.data.info('slutt').nokkel))
        rap = self.port(tekst, 'rap')
        self.assertIn('skjevt', self.rimfeil(rap)[0]['melding'])
        sang = self.port(tekst, 'sang')
        self.assertTrue(sang['godkjent'], sang['feil'])
        self.assertTrue(any('skjevt' in a['melding'] for a in sang['advarsler']))

    def test_flow_is_strict_only_with_streng(self):
        tekst = '[Verse 1]\n{flow A 4}\n{rim AA}\nsol sol sol sol\nsol sol sol stol\n{flow A 4}\nsol sol sol sol sol stol\n'
        self.assertFalse(self.port(tekst)['godkjent'])
        self.assertTrue(self.port(tekst, streng=False)['godkjent'])

    def test_rap_section_gets_default_requirement(self):
        self.assertEqual(self.port('[Rap]\nsol\nhus\n')['rimkrav'], 1)

    def test_cli_exit_code_batch_and_json(self):
        tmp = Path(self.tmp.name)
        god, darlig = tmp / 'god.txt', tmp / 'darlig.txt'
        god.write_text(REN, encoding='utf-8')
        darlig.write_text(REN.replace('glasset er fall', 'glasset er hus'), encoding='utf-8')
        base = [sys.executable, str(ROOT / 'rim-bm'), '--wordlist', str(self.words), '--ingen-cache']
        ok = subprocess.run(base + ['--tekst', str(god), '--sjekk', '--streng', '--profil', 'rap'],
                            capture_output=True, text=True)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn('Port (streng, rap): GODKJENT', ok.stdout)
        begge = subprocess.run(base + ['--tekst', str(god), str(darlig), '--sjekk', '--streng', '--profil', 'rap'],
                               capture_output=True, text=True)
        self.assertEqual(begge.returncode, 1, begge.stderr)
        self.assertIn(f'== {darlig} ==', begge.stdout)
        self.assertIn('IKKE GODKJENT', begge.stdout)
        js = subprocess.run(base + ['--tekst', str(god), str(darlig), '--sjekk', '--streng', '--profil', 'rap', '--json'],
                            capture_output=True, text=True)
        res = json.loads(js.stdout)
        self.assertEqual([r['port']['godkjent'] for r in res], [True, False])
        self.assertEqual(res[1]['fil'], str(darlig))
        ett = subprocess.run(base + ['--tekst', str(god), '--json'], capture_output=True, text=True)
        self.assertIn('seksjoner', json.loads(ett.stdout))  # én fil: samme form som før
        uten = subprocess.run(base + ['--tekst', str(god), '--streng'], capture_output=True, text=True)
        self.assertEqual(uten.returncode, 2)
        self.assertIn('--streng krever --sjekk', uten.stderr)


if __name__ == '__main__':
    unittest.main()
