# Låtskriver

Norsk låtskriverprompt og rimverktøy for bokmål.

- Bruk [Låtskriver.md](Låtskriver.md) som instruksjon til en språkmodell.
- Se [dicts/README.md](dicts/README.md) for Python-verktøyet og kontrollprofiler.
- Se [eval/README.md](eval/README.md) for å måle om en endring gjør tekstene bedre.
- Se [AGENTS.md](AGENTS.md) for beslutninger, verifikasjon og videre arbeid.

Krever Python 3.10 eller nyere:

```bash
python3 dicts/rim-bm kald --vanlige -n 12
python3 dicts/rim-bm --tekst lat.txt --sjekk --profil sang
python3 dicts/rim-bm --tekst lat.txt --sjekk --streng --profil rap   # port: rim og innhold, ja/nei
python3 dicts/rim-bm --krok "Jeg retter én feil om gangen" "Hodet er klart, jeg tar min fart"
```

Profiler: `sang`, `rap`, `hoggorm` (standard). Private låter og referanser følger
ikke med. Rim og stavelser er tekstbaserte anslag, ikke en lydtest.

Raskest fra 2.9: i Claude Code, be om en rap- eller Hoggorm-låt med ferdigheten
[skriv-lat](.claude/skills/skriv-lat/SKILL.md). Claude skriver, kjører rimporten
og retter selv til den er grønn, og lagrer teksten i `tekster/utkast/`. Sang, bare refreng og omskriving går rett
etter `Låtskriver.md`, med porten bare som informasjon (se blindtesten i `eval/resultater/`).

Arbeidsflyt fra 2.7: kroken velges i et krokverksted med `rim-bm --krok`, og
låter som er klare for Suno, får en lyttelogg fra [maler/lyttelogg.md](maler/lyttelogg.md).
Første versjon har rene seksjonsmerker som `[Verse 1]`; beskrivelser legges til etter lytting.
Et lokalt Hoggorm-arkiv i `artists/Hoggorm/studio/` brukes automatisk i
Hoggorm-profilen. Mappa er ignorert av git og skal ikke committes.

Testene kjøres fra prosjektroten med
`python3 -m unittest discover -s dicts/tester -v`.
[CI-oppsettet](.github/workflows/tests.yml) kjører samme suite på Python 3.10 og 3.14.

Datakilder og deres lisenser står i [datadokumentasjonen](dicts/README.md#data-og-kreditering).
Det er foreløpig ikke valgt en egen lisens for koden og promptene.

## Prøv Låtduell i Claude Code

```text
/latduell Mørk pop, kvinnelig alt, nitti BPM. Hun lar lyset stå og går.
```

[Arbeidsflyten](.claude/skills/latduell/SKILL.md) utvikler fem konsepter.
Tre separate skriveagenter får hvert sitt konsept og skriver fire verslinjer
og et refreng. En fjerde agent ser kun bestillingen og de anonyme skissene.
Legg til «jeg vil velge selv» for å få A/B/C og velge tre linjer inkludert kroken.
Disse skal stå ordrett i den ferdige låta. Dette krever flere modellkall enn
vanlig skriving. Eksperimentet endrer ikke standardflyten.

Du kan også bruke Python alene med tre egne tekstfiler. Hver må inneholde
[Verse 1], fire linjer, [Chorus] og refrengtekst. Sett merkene på egne linjer.

```bash
python3 eval/latduell.py .latduell/demo blind en.txt to.txt tre.txt
python3 eval/latduell.py .latduell/demo vis
python3 eval/latduell.py .latduell/demo velg B 1 3 5
python3 eval/latduell.py .latduell/demo sjekk ferdig.txt
```

Bruk en ny mappe per runde. Python stokker og nummererer skissene, lagrer
valget og gir feilkode hvis en valgt linje mangler i ren sangtekst. Kontrollen
ser etter minst én forekomst uansett plassering. Python skriver ingen tekst
og bedømmer ikke kvaliteten. Mappa .latduell/ er ignorert av Git.
